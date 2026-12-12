# Copyright 2026 Biricon IT Services GmbH
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
{
    "name": "Project Portal Tags",
    "summary": "Show the tags of a task in the customer portal, with a ready-made tag 'Waiting for customer'",
    "description": """
The task list and the task page of the customer portal show the tags of each task next to its name.
A tag 'Waiting for customer' (red) is created: whoever from the customer side opens the portal sees at a glance
which tasks are waiting for them, no matter which employee of the customer it is. Tags are shown as they are
named, so only give tags names that are meant for the customer.
""",
    "version": "19.0.1.1.0",
    "category": "Services/Project",
    "author": "Biricon IT Services GmbH",
    "website": "https://www.biricon.eu",
    "license": "AGPL-3",
    "depends": ["project"],
    "data": ["data/tag.xml", "views/portal_templates.xml"],
    "assets": {"web.assets_frontend": ["project_portal_tags/static/src/scss/portal_tasks.scss"]},
    "installable": True,
    "application": False,
}
