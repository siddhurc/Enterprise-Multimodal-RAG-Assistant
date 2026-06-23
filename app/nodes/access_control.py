def access_control(state):

    department = state["user_department"]

    return {
        "retrieval_filter": {
            "department": department
        }
    }