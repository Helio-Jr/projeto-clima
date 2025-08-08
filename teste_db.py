from dependencies.dependencies import iniciar_sessao
from sqlalchemy.orm import Session

session = iniciar_sessao()
print(session.tables())