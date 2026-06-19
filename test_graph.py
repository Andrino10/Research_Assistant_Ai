from graph.workflow import graph

result = graph.invoke(
    {
        "question": "Apa itu penelitian kuantitatif?"
    }
)

print("\n===== HASIL =====\n")
print(result["answer"])