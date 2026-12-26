
import networkx as nx

G = nx.DiGraph()

# Define valid task dependencies
G.add_edges_from([

    ("identify_student", "retrieve_transcript"),

    ("retrieve_transcript", "check_prerequisites"),

    ("retrieve_course", "check_prerequisites"),

    ("retrieve_policy", "check_restrictions"),

    ("retrieve_policy", "check_availability"),

    ("retrieve_transcript", "check_restrictions"),

    ("retrieve_course", "check_availability"),

    ("check_prerequisites", "determine_eligibility"),

    ("check_restrictions", "determine_eligibility"),

    ("check_availability", "determine_eligibility"),

    ("determine_eligibility", "generate_response")

])


# Print valid execution order
def execute_plan():

    if nx.is_directed_acyclic_graph(G):

        print("\nValid DAG")

        print("\nExecution Order:")

        for task in nx.topological_sort(G):
            print("->", task)

    else:

        print("Invalid DAG: Cycle detected!")


# Identify independent tasks
def show_independent_tasks():

    print("\nIndependent Tasks:")

    tasks = [
        "retrieve_transcript",
        "retrieve_course",
        "retrieve_policy"
    ]

    for task in tasks:
        print("->", task)


# Add incorrect dependency and detect cycle
def detect_cycle():

    print("\nAdding incorrect dependency...")

    G.add_edge(
        "generate_response",
        "identify_student"
    )

    if not nx.is_directed_acyclic_graph(G):

        print("Invalid DAG: Cycle detected!")

        print("Cycle:", nx.find_cycle(G))


# Remove incorrect dependency
def restore_valid_dag():

    print("\nRemoving incorrect dependency...")

    G.remove_edge(
        "generate_response",
        "identify_student"
    )

    if nx.is_directed_acyclic_graph(G):

        print("Valid DAG restored!")

        print("\nNew Execution Order:")

        for task in nx.topological_sort(G):
            print("->", task)


# Main execution
if __name__ == "__main__":

    execute_plan()

    show_independent_tasks()

    detect_cycle()

    restore_valid_dag()
