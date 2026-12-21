---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
  trial: false
  try_now: false
api_count: 0
artifact_total: 7
common:
- group: docs
  title: RDP Connection Schema
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/rdp/refs/heads/main/json-schema/rdp-connection.json
- group: docs
  title: RDP Session Schema
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/rdp/refs/heads/main/json-schema/rdp-session-schema.json
- group: design
  title: RDP Connection Structure
  type: JSONStructure
  url: https://raw.githubusercontent.com/api-evangelist/rdp/refs/heads/main/json-structure/rdp-connection-structure.json
- group: design
  title: RDP JSON-LD Context
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/rdp/refs/heads/main/json-ld/rdp-context.jsonld
- group: build
  title: RDP Connection Example
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/rdp/refs/heads/main/examples/rdp-connection-example.json
- group: build
  title: RDP Session Example
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/rdp/refs/heads/main/examples/rdp-session-example.json
- group: design
  title: RDP Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/rdp/refs/heads/main/vocabulary/rdp-vocabulary.yml
- group: docs
  title: MS-RDPBCGR Remote Desktop Protocol Basic Connectivity and Graphics Remoting
  type: Specification
  url: https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-rdpbcgr/
- group: docs
  title: MS-RDSOD Remote Desktop Services Protocols Overview
  type: Specification
  url: https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-rdsod/
- group: docs
  title: Microsoft Remote Desktop Services Documentation
  type: Documentation
  url: https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/welcome-to-rds
- group: docs
  title: LSEG Refinitiv Data Platform APIs
  type: Documentation
  url: https://developers.lseg.com/en/api-catalog/refinitiv-data-platform/refinitiv-data-platform-apis
created: '2025-01-01'
description: The Remote Desktop Protocol (RDP) is a proprietary network protocol developed by Microsoft that provides a graphical interface to connect to another computer over a network. RDP transmits keyboard, mouse, display, and audio data between client and host, enabling remote administration, virtual desktops, and remote work scenarios. The protocol typically operates on TCP and UDP port 3389 and is defined in the MS-RDPBCGR open specification. It is implemented by Microsoft's Remote Desktop Services as well as third-party clients across Windows, macOS, Linux, iOS, and Android. The RDP acronym is also shared with the Refinitiv Data Platform (LSEG), a cloud REST API platform for financial market data, historical pricing, ESG, and analytics.
examples:
- key_count: 18
  name: RDP Connection Example
  slug: rdp-connection-example
- key_count: 12
  name: RDP Session Example
  slug: rdp-session-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rdp.png
json_schemas:
- name: RDP Connection
  property_count: 17
  slug: rdp-connection
- name: RDP Session
  property_count: 11
  slug: rdp-session
json_structures:
- name: RDP Connection Structure
  property_count: 0
  slug: rdp-connection-structure
jsonld:
- class_count: 9
  name: Rdp Context
  property_count: 18
  slug: rdp-context
layout: provider
modified: '2026-05-02'
name: RDP
nav: Providers
network: true
overview: 'RDP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Data, LSEG, Microsoft, Networking, and RDP.


  The RDP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RDP''s developer surface includes code examples, documentation, and 9 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RDP — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rdp-jsonschema-spectral-rules
screenshot: https://apis.io/screenshots/rdp/rdp-2026-06-20T192627.png
slug: rdp
tags:
- Financial Data
- LSEG
- Microsoft
- Networking
- RDP
- Remote Access
- Remote Desktop
- Refinitiv
---
