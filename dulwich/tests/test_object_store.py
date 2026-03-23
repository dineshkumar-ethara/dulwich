"""Tests for the object store interface."""
from unittest import skipUnless
from dulwich.index import commit_tree
from dulwich.object_store import iter_tree_contents, peel_sha
from dulwich.objects import Blob, TreeEntry
from dulwich.protocol import DEPTH_INFINITE
from .utils import make_object, make_tag
try:
    from unittest.mock import patch
except ImportError:
    patch = None
testobject = make_object(Blob, data=b'yummy data')

class ObjectStoreTests:

    def test_determine_wants_all(self):
        pass

    def test_determine_wants_all_zero(self):
        pass

    @skipUnless(patch, 'Required mock.patch')
    def test_determine_wants_all_depth(self):
        pass

    def test_get_depth(self):
        pass

    def test_iter(self):
        pass

    def test_get_nonexistant(self):
        pass

    def test_contains_nonexistant(self):
        pass

    def test_add_objects_empty(self):
        pass

    def test_add_commit(self):
        pass

    def test_store_resilience(self):
        """Test if updating an existing stored object doesn't erase the
        object from the store.
        """
        pass

    def test_add_object(self):
        pass

    def test_add_objects(self):
        pass

    def test_tree_changes(self):
        pass

    def test_iter_tree_contents(self):
        pass

    def test_iter_tree_contents_include_trees(self):
        pass

    def make_tag(self, name, obj):
        pass

    def test_peel_sha(self):
        pass

    def test_get_raw(self):
        pass

    def test_close(self):
        pass

class PackBasedObjectStoreTests(ObjectStoreTests):

    def tearDown(self):
        pass

    def test_empty_packs(self):
        pass

    def test_pack_loose_objects(self):
        pass

    def test_repack(self):
        pass

    def test_repack_existing(self):
        pass