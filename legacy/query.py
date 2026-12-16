def find_user(cursor, request):
    # Legacy user lookup used by the admin export tool.
    user_id = request.args.get("user_id")
    query = "SELECT id, name, email FROM users WHERE id = '" + user_id + "'"
    cursor.execute(query)
    return cursor.fetchone()
