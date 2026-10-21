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

from ddrive.setup.setupjob import SetupJob

from ddrive.dbsetup import DBSetup

from ddrive.helper import getExtensions

from ddrive.jdbcdriver.configuration import g_agent
from ddrive.jdbcdriver.configuration import g_java
from ddrive.jdbcdriver.configuration import g_protocol
from ddrive.jdbcdriver.configuration import g_script
from ddrive.jdbcdriver.configuration import g_service

from ddrive.configuration import g_extension

# pythonloader looks for a static g_ImplementationHelper variable
g_ImplementationHelper = unohelper.ImplementationHelper()
g_ImplementationName = 'io.github.prrvchr.dDriveOOo.Setup'
g_ServiceNames = ('io.github.prrvchr.dDriveOOo.Setup',
                  'com.sun.star.task.Job')


class Setup(SetupJob):
    _implementation = g_ImplementationName
    _services = g_ServiceNames

    def _getSetupKwargs(self):
        return {'database': DBSetup(self._ctx),
                'java': (g_extension, g_java, g_script),
                'agent': (g_service, g_protocol, g_agent),
                'python': True,
                'extensions': getExtensions()}


g_ImplementationHelper.addImplementation(Setup,
                                         g_ImplementationName,
                                         g_ServiceNames)
