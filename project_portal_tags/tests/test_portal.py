from odoo.tests import HttpCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestPortalTags(HttpCase):

    def test_tags_show_in_list_and_on_the_task_page(self):
        portal = new_test_user(self.env, login="tagportal", groups="base.group_portal")
        project = self.env["project.project"].create({
            "name": "Tag test", "privacy_visibility": "portal", "partner_id": portal.partner_id.id})
        project.message_subscribe(partner_ids=portal.partner_id.ids)
        tag = self.env.ref("project_portal_tags.tag_waiting_customer")
        other = self.env["project.tags"].create({"name": "Internal note"})
        task = self.env["project.task"].create({
            "name": "Send us the access data", "project_id": project.id, "partner_id": portal.partner_id.id,
            "tag_ids": [(6, 0, (tag | other).ids)]})
        self.authenticate("tagportal", "tagportal")
        page = self.url_open(task.access_url).text
        self.assertTrue("Waiting for customer" in page or "Wartet auf Kunde" in page, page[page.find("<h3"):][:600])
        listing = self.url_open("/my/tasks").text
        self.assertIn("Send us the access data", listing)
        self.assertTrue("Waiting for customer" in listing or "Wartet auf Kunde" in listing)
        # the tag comes before the name (a long name is cut with an ellipsis)
        cut = "Wartet auf Kunde" if "Wartet auf Kunde" in listing else "Waiting for customer"
        self.assertLess(listing.index(cut), listing.index("Send us the access data"))

    def test_tag_is_translated(self):
        tag = self.env.ref("project_portal_tags.tag_waiting_customer")
        self.assertEqual(tag.with_context(lang="de_DE").name, "Wartet auf Kunde")
