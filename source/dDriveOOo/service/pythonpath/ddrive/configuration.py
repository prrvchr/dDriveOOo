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

# Provider configuration
g_scheme = 'vnd-dropbox'
g_extension = 'dDriveOOo'
g_identifier = f'io.github.prrvchr.{g_extension}'

g_provider = 'Dropbox'
g_host = 'api.dropboxapi.com'
g_version = '2'
g_url = f'https://{g_host}/{g_version}'
g_upload = f'https://content.dropboxapi.com/{g_version}'

g_userfields = 'id,userPrincipalName,displayName'
g_drivefields = 'id,createdDateTime,lastModifiedDateTime,name'
g_itemfields = f'{g_drivefields},file,size,parentReference'
g_pages = 10

# Data chunk: 327680 (320Ko) is the Request iter_content() buffer_size, must be a multiple of 64
g_chunk = 320 * 1024

g_ucpfolder = 'application/vnd.dropbox-apps.folder'
g_ucplink   = 'application/vnd.dropbox-apps.link'  # noqa

g_doc_map = {'application/vnd.microsoft-apps.document':     'application/vnd.oasis.opendocument.text',              # noqa
             'application/vnd.microsoft-apps.spreadsheet':  'application/x-vnd.oasis.opendocument.spreadsheet',     # noqa
             'application/vnd.microsoft-apps.presentation': 'application/vnd.oasis.opendocument.presentation',      # noqa
             'application/vnd.microsoft-apps.drawing':      'application/pdf'}                                      # noqa

# Logging required global variable
g_basename = 'ContentProvider'
g_defaultlog = f'{g_identifier}.Drive'
g_synclog = f'{g_identifier}.Replicator'
g_errorlog = f'{g_identifier}.Error'
