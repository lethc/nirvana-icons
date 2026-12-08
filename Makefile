# Maintainer shortcuts. Users only need ./install.sh.
DIST ?= dist
ARCHIVE = $(DIST)/nirvana-icons.tar.xz

.PHONY: release test install uninstall clean

# The prebuilt archive install.sh downloads; attach both files to a GitHub
# release (gh release create vX.Y $(ARCHIVE) $(ARCHIVE).sha256).
release:
	python3 tools/install_theme.py --source . --pack $(ARCHIVE)
	@ls -lh $(ARCHIVE) $(ARCHIVE).sha256

test:
	python3 -m unittest discover -s tests

install:
	./install.sh

uninstall:
	./install.sh -r

clean:
	rm -rf $(DIST)
