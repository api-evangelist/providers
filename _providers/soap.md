---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
api_count: 1
apis:
- description: SOAP Version 1.2 (W3C Recommendation, 2003/2007 Second Edition) is a lightweight protocol for exchanging structured information in a decentralized, distributed environment. It defines an XML message f
  name: SOAP 1.2 Protocol
  slug: soap-protocol
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/soap/plans/soap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/soap/rate-limits/soap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/soap/finops/soap-finops.yml
  title: ''
  type: FinOps
  url: finops/soap-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.w3.org/
- group: auth
  href: https://artifacts.apis.io/soap/security/soap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soap-domain-security.yml
- group: docs
  title: ''
  type: W3C SOAP 1.2 Specification
  url: https://www.w3.org/TR/soap12-part1/
- group: other
  title: ''
  type: W3C SOAP 1.2 Adjuncts
  url: https://www.w3.org/TR/soap12-part2/
- group: docs
  title: ''
  type: W3C SOAP Specifications Index
  url: https://www.w3.org/TR/soap/
- group: other
  title: ''
  type: SOAP 1.1 Note
  url: https://www.w3.org/TR/2000/NOTE-SOAP-20000508/
- group: other
  title: ''
  type: W3C XML Protocol Working Group
  url: https://www.w3.org/2000/xp/Group/
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/SOAP
- group: docs
  href: https://artifacts.apis.io/soap/json-schema/soap-envelope.json
  title: ''
  type: JSONSchema
  url: json-schema/soap-envelope.json
- group: docs
  href: https://artifacts.apis.io/soap/json-schema/soap-header.json
  title: ''
  type: JSONSchema
  url: json-schema/soap-header.json
- group: docs
  href: https://artifacts.apis.io/soap/json-schema/soap-body.json
  title: ''
  type: JSONSchema
  url: json-schema/soap-body.json
- group: docs
  href: https://artifacts.apis.io/soap/json-schema/soap-fault.json
  title: ''
  type: JSONSchema
  url: json-schema/soap-fault.json
- group: design
  href: https://artifacts.apis.io/soap/json-ld/soap-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/soap-context.jsonld
- group: design
  href: https://artifacts.apis.io/soap/vocabulary/soap-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soap-vocabulary.yml
created: '2025'
description: SOAP (Simple Object Access Protocol) is an XML-based messaging protocol for exchanging structured information in web services, standardized by W3C as SOAP 1.2 (2003). It provides a platform-independent, language-neutral framework for web service communication with built-in standards for security (WS-Security), reliable messaging (WS-ReliableMessaging), and transactions (WS-Transaction). SOAP messages consist of an Envelope containing an optional Header and a required Body.
examples:
- key_count: 4
  name: SOAP Envelope Example
  slug: soap-envelope-example
finops:
- has_sources: false
  method: generated
  name: SOAP Finops
  primary_unit: request
  service_category: API
  slug: soap-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/soap.png
json_schemas:
- name: SOAP Body
  property_count: 2
  slug: soap-body
- name: SOAP Envelope
  property_count: 3
  slug: soap-envelope
- name: SOAP Fault
  property_count: 5
  slug: soap-fault
- name: SOAP Header Block
  property_count: 6
  slug: soap-header-block
- name: SOAP Header
  property_count: 1
  slug: soap-header
json_structures:
- name: SOAP Envelope Structure
  property_count: 0
  slug: soap-envelope-structure
jsonld:
- class_count: 6
  name: Soap Context
  property_count: 13
  slug: soap-context
layout: provider
modified: '2026-05-02'
name: SOAP
nav: Providers
network: true
overview: 'SOAP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SOAP, Messaging Protocol, Web Services, XML, and W3C Standard.


  The SOAP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: SOAP Plans Pricing
  plan_count: 3
  slug: soap-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: SOAP Rate Limits
  slug: soap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SOAP — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: soap-jsonschema-spectral-rules
screenshot: https://apis.io/screenshots/soap/soap-2026-06-20T194116.png
security:
- kind: domain-security
  name: SOAP Domain Security
  slug: soap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: soap
tags:
- SOAP
- Messaging Protocol
- Web Services
- XML
- W3C Standard
- Enterprise Integration
- WS-Star
website: https://www.w3.org/
---
