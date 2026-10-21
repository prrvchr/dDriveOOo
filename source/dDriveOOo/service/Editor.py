#!
# -*- coding: utf-8 -*-

"""
╔════════════════════════════════════════════════════════════════════════════════════╗
║                                                                                    ║
║   Copyright (c) 2020-26 https://prrvchr.github.io                                  ║
║                                                                                    ║
║   This Source Code Form is subject to the terms of the Mozilla Public              ║
║   License, v. 2.0. If a copy of the MPL was not distributed with this              ║
║   file, You can obtain one at https://mozilla.org/MPL/2.0/.                        ║
║                                                                                    ║
╚════════════════════════════════════════════════════════════════════════════════════╝
"""

import unohelper

from ddrive.editor.editorjob import EditorJob

# pythonloader looks for a static g_ImplementationHelper variable
g_ImplementationHelper = unohelper.ImplementationHelper()
g_ImplementationName = 'io.github.prrvchr.dDriveOOo.Editor'
g_ServiceNames = ('io.github.prrvchr.dDriveOOo.Editor',
                  'com.sun.star.task.Job')


class Editor(EditorJob):
    _implementation = g_ImplementationName
    _services = g_ServiceNames


g_ImplementationHelper.addImplementation(Editor,
                                         g_ImplementationName,
                                         g_ServiceNames)
