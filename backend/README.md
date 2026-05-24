Architecture du backend

```bash
backend/
├── tests
│   ├── unit_tests         # tests individuels sur les méthodes
│   ├── integration_tests  # tests de la connection entre les composantes de l'application (can it do something at all?)
│   └── functional_tests   # tests sur les résultats attendus (can the app do it well?)
├── src
│   ├── utils               # fonctions utilitaires
│   ├── services            # actions sur les objets du modèle
│   ├── routes              # requêtes (validation exécution, réponse)
│   ├── models              # représentation des données
│   ├── main.py             # branchement du backend
│   └── config.py           # configuration du backend / variables d'environnement
├── _experimentation        # essais de fonctionnalités avant implémentation
└── README.md
```

---

Aperçu des données

```jsonc
{
  // Example schema for flashcards data
  "folder_class": {
    "name": "string",
    "description": "string",
    "sets": []
  },

  "set_class": {
    "name": "string",
    "description": "string",
    "items": []
  },

  "flashcard_class": {
    "front": "flashcard_side_class",
    "back": "flashcard_side_class"
  },

  "flashcard_side_class": {
    "text": "string",
    "media": "string (URL or file path)"
  }
}
```
