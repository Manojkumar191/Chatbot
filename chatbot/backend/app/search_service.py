"""Web search service using Tavily API with LangChain integration."""
import os
import logging
from typing import List, Dict, Any, Optional
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_groq import ChatGroq
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from app.config import settings
from app.theme_filter import get_current_theme_filter

logger = logging.getLogger(__name__)


class SearchService:
    """Web search service using Tavily and LangChain."""
    
    def __init__(self):
        """Initialize the search service with Tavily API."""
        self.tavily_api_key = settings.tavily_api_key
        self.groq_api_key = settings.groq_api_key
        self.theme_filter = get_current_theme_filter()
        
        if not self.tavily_api_key:
            logger.warning("Tavily API key not found. Search functionality will be limited.")
            self.search_tool = None
            self.agent = None
        else:
            try:
                # Set environment variable for Tavily
                os.environ["TAVILY_API_KEY"] = self.tavily_api_key
                
                # Initialize Tavily search tool
                self.search_tool = TavilySearchResults(
                    max_results=5,
                    search_depth="advanced",
                    include_answer=True,
                    include_raw_content=False
                )
                
                # Initialize Groq LLM for the agent
                self.llm = ChatGroq(
                    groq_api_key=self.groq_api_key,
                    model_name=settings.groq_model,
                    temperature=0.7
                )
                
                # Create prompt template for current theme
                system_message = f"""You are a helpful AI assistant focused on {self.theme_filter.theme}.

{self.theme_filter.theme_description}

You have access to web search capabilities to find the most current information about {self.theme_filter.theme} topics.

When answering questions:
1. Use the search tool to find current, accurate information
2. Focus on practical, actionable advice
3. Cite sources when providing specific facts or statistics
4. Keep responses clear, concise, and helpful
5. Stay focused on {self.theme_filter.theme} topics

If a question is not related to {self.theme_filter.theme}, politely redirect the conversation to relevant topics."""

                self.prompt = ChatPromptTemplate.from_messages([
                    ("system", system_message),
                    ("human", "{input}"),
                    ("placeholder", "{agent_scratchpad}")
                ])
                
                # Create the agent
                tools = [self.search_tool]
                agent = create_tool_calling_agent(self.llm, tools, self.prompt)
                self.agent_executor = AgentExecutor(
                    agent=agent,
                    tools=tools,
                    verbose=True,
                    max_iterations=3,
                    handle_parsing_errors=True
                )
                
                logger.info("Search service initialized successfully with Tavily API")
                
            except Exception as e:
                logger.error(f"Error initializing search service: {e}")
                self.search_tool = None
                self.agent = None
    
    def is_available(self) -> bool:
        """Check if search service is available."""
        return self.search_tool is not None and self.agent_executor is not None
    
    async def search_and_answer(self, query: str) -> Dict[str, Any]:
        """
        Search the web and generate an answer based on results.
        
        Args:
            query: The search query
            
        Returns:
            Dictionary with answer and sources
        """
        if not self.is_available():
            return {
                "success": False,
                "error": "Search service is not available. Please configure Tavily API key.",
                "answer": f"I don't have access to web search at the moment. I can still help with general {self.theme_filter.theme} questions based on my training data."
            }
        
        try:
            # Use the agent to search and answer
            result = self.agent_executor.invoke({"input": query})
            
            return {
                "success": True,
                "answer": result.get("output", "No answer generated"),
                "query": query,
                "search_enabled": True
            }
            
        except Exception as e:
            logger.error(f"Search error: {e}")
            return {
                "success": False,
                "error": f"Search failed: {str(e)}",
                "answer": f"I encountered an error while searching. Let me try to answer based on my existing knowledge about {self.theme_filter.theme}."
            }
    
    async def simple_search(self, query: str) -> List[Dict[str, Any]]:
        """
        Perform a simple search without AI processing.
        
        Args:
            query: The search query
            
        Returns:
            List of search results
        """
        if not self.search_tool:
            return []
        
        try:
            results = self.search_tool.invoke({"query": query})
            return results
        except Exception as e:
            logger.error(f"Simple search error: {e}")
            return []


# Create global instance
search_service = SearchService()
