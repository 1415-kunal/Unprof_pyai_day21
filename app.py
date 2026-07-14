from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

# Load environment variables
load_dotenv()

# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load saved FAISS vector database
vector_store = FAISS.load_local(
    "vector_store",
    embeddings,
    allow_dangerous_deserialization=True
)

print("Vector Store Loaded Successfully!")

# Create Retriever
retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)

# Load Gemini Model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

# Prompt Template
prompt = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are a helpful AI assistant.

Answer ONLY using the provided context.

If the answer is not present in the context, reply:
"I couldn't find the answer in the provided document."

Context:
{context}

Question:
{question}

Answer:
"""
)

# Take user input
query = input("\nEnter your question: ")

# Retrieve relevant chunks
retrieved_docs = retriever.invoke(query)

print("\n" + "=" * 60)
print("Top 3 Relevant Chunks")
print("=" * 60)

for i, doc in enumerate(retrieved_docs, start=1):
    print(f"\nChunk {i}\n")
    print(doc.page_content)
    print("-" * 60)

# Convert chunks into context
context = "\n\n".join(
    doc.page_content for doc in retrieved_docs
)

# Create final prompt
final_prompt = prompt.format(
    context=context,
    question=query
)

# Generate answer
response = llm.invoke(final_prompt)

print("\n" + "=" * 60)
print("AI Answer")
print("=" * 60)
print(response.content)