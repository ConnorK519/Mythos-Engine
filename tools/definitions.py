tools = [{
    'type': 'function',
    'function': {
        'name': 'generate_npc',
        'description': 'Generates an outline for a dnd character with stats.',
        'parameters': {
            'type': 'object',
            'properties': {
                'gender': {
                    'type': 'string',
                    'description': 'Defines the characters sex.',
                    'enum': ["Male", "Female"]
                },
            },
            'required': [],
        },
    },
},
]
