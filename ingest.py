from graph import graph_db

query = """
CREATE (d:Director {name: 'Christopher Nolan'})
CREATE (m1:Movie {title: 'Inception'})
CREATE (m2:Movie {title: 'Interstellar'})
CREATE (a1:Actor {name: 'Leonardo DiCaprio'})
CREATE (a2:Actor {name: 'Matthew McConaughey'})

CREATE (d)-[:DIRECTED]->(m1)
CREATE (d)-[:DIRECTED]->(m2)

CREATE (a1)-[:ACTED_IN]->(m1)
CREATE (a2)-[:ACTED_IN]->(m2)
"""

graph_db.run_query(query)
print("Data inserted.")