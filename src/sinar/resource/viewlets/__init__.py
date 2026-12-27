from plone.app.contenttypes.utils import replace_link_variables_by_paths
from plone.app.layout.viewlets import ViewletBase


class CitationViewlet(ViewletBase):

    def link_url(self, link):
        """Expand Plone's stored URL variables in the linked item's context."""
        return replace_link_variables_by_paths(link, link.remoteUrl)
