# -*- coding: utf-8 -*-
from plone import api
from plone.app.testing import setRoles, TEST_USER_ID
from Products.Five.browser import BrowserView
from sinar.resource.interfaces import ISinarResourceLayer
from sinar.resource.testing import (
    SINAR_RESOURCE_FUNCTIONAL_TESTING,
    SINAR_RESOURCE_INTEGRATION_TESTING,
)
from zope.component import queryMultiAdapter
from zope.interface import alsoProvides
from zope.viewlet.interfaces import IViewletManager

import unittest


class ViewletIntegrationTest(unittest.TestCase):

    layer = SINAR_RESOURCE_INTEGRATION_TESTING

    def setUp(self):
        self.portal = self.layer['portal']
        self.app = self.layer['app']
        self.request = self.app.REQUEST
        setRoles(self.portal, TEST_USER_ID, ['Manager'])
        api.content.create(self.portal, 'Resource', 'resource')

    def test_cited_by_is_registered(self):
        view = BrowserView(self.portal['resource'], self.request)
        manager_name = 'plone.belowcontentbody'
        alsoProvides(self.request, ISinarResourceLayer)
        manager = queryMultiAdapter(
            (self.portal['resource'], self.request, view),
            IViewletManager,
            manager_name,
            default=None
        )
        self.assertIsNotNone(manager)
        manager.update()
        my_viewlet = [v for v in manager.viewlets if v.__name__ == 'cited-by']  # NOQA: E501
        self.assertEqual(len(my_viewlet), 1)


class ViewletFunctionalTest(unittest.TestCase):

    layer = SINAR_RESOURCE_FUNCTIONAL_TESTING

    def setUp(self):
        self.portal = self.layer['portal']
        setRoles(self.portal, TEST_USER_ID, ['Manager'])
