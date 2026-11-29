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
artifact_total: 12
asyncapis:
- description: AsyncAPI specification describing WebSocket communication patterns as defined by RFC 6455. WebSockets provide full-duplex communication channels over a single TCP connection, enabling real-time bidire
  name: WebSocket Communication API
  slug: websockets
common:
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/websockets
- group: docs
  href: https://artifacts.apis.io/websockets/asyncapi/websockets.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/websockets.yml
- group: docs
  href: https://artifacts.apis.io/websockets/json-schema/websocket-handshake-request.json
  title: ''
  type: JSONSchema
  url: json-schema/websocket-handshake-request.json
- group: docs
  href: https://artifacts.apis.io/websockets/json-schema/websocket-handshake-response.json
  title: ''
  type: JSONSchema
  url: json-schema/websocket-handshake-response.json
- group: docs
  href: https://artifacts.apis.io/websockets/json-schema/websocket-frame.json
  title: ''
  type: JSONSchema
  url: json-schema/websocket-frame.json
- group: docs
  href: https://artifacts.apis.io/websockets/json-schema/websocket-message.json
  title: ''
  type: JSONSchema
  url: json-schema/websocket-message.json
- group: docs
  href: https://artifacts.apis.io/websockets/json-schema/websocket-close-code.json
  title: ''
  type: JSONSchema
  url: json-schema/websocket-close-code.json
- group: design
  href: https://artifacts.apis.io/websockets/json-structure/websocket-message-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/websocket-message-structure.json
- group: design
  href: https://artifacts.apis.io/websockets/json-ld/websockets-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/websockets-context.jsonld
- group: design
  href: https://artifacts.apis.io/websockets/vocabulary/websockets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/websockets-vocabulary.yml
- group: docs
  title: ''
  type: Specification
  url: https://www.rfc-editor.org/rfc/rfc6455
- group: other
  title: ''
  type: Living Standard
  url: https://websockets.spec.whatwg.org/
- group: docs
  title: ''
  type: MDN Documentation
  url: https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API
created: '2025-01-01'
description: WebSockets is a communication protocol providing full-duplex communication channels over a single TCP connection, enabling real-time data exchange between client and server. Standardized by RFC 6455 and the WHATWG Living Standard, it is fundamental to modern web architecture and enables reliable bidirectional communication between systems.
examples:
- key_count: 5
  name: Websocket Close Example
  slug: websocket-close-example
- key_count: 5
  name: Websocket Handshake Example
  slug: websocket-handshake-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/websockets.png
json_schemas:
- name: WebSocket Close Status Code
  property_count: 2
  slug: websocket-close-code
- name: WebSocket Frame
  property_count: 10
  slug: websocket-frame
- name: WebSocket Handshake Request
  property_count: 4
  slug: websocket-handshake-request
- name: WebSocket Handshake Response
  property_count: 3
  slug: websocket-handshake-response
- name: WebSocket Message
  property_count: 6
  slug: websocket-message
json_structures:
- name: Websocket Message Structure
  property_count: 0
  slug: websocket-message-structure
jsonld:
- class_count: 0
  name: Websockets Context
  property_count: 18
  slug: websockets-context
layout: provider
modified: '2026-05-03'
name: WebSockets
nav: Providers
network: true
overview: 'WebSockets is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Full Duplex, Networking, Real-Time Communication, RFC 6455, and Web Technology.


  The WebSockets catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 31
  extends:
  - spectral:asyncapi
  name: WebSockets — asyncapi rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 4
  slug: websockets-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WebSockets — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: websockets-jsonschema-spectral-rules
screenshot: https://apis.io/screenshots/websockets/websockets-2026-06-20T201337.png
slug: websockets
tags:
- Full Duplex
- Networking
- Real-Time Communication
- RFC 6455
- Web Technology
- Real-Time
---
