---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 316
  human_in_the_loop: 0
  name: ConvertAPI Agentic Access
  operation_count: 320
  slug: convertapi-agentic-access
  summary_line: 320 operations · 316 acting
api_count: 1
apis:
- baseURL: https://v2.convertapi.com
  baseurl_source: declared
  description: File Conversion API call
  name: ConvertAPI Conversion API
  slug: convertapi-conversion-api
- baseURL: https://v2.convertapi.com
  baseurl_source: declared
  description: ConvertAPI temporary file storage
  name: ConvertAPI File Server API
  slug: convertapi-file-server-api
- baseURL: https://v2.convertapi.com
  baseurl_source: declared
  description: API User
  name: ConvertAPI User API
  slug: convertapi-user-api
artifact_total: 21
collections:
- collection_type: open
  name: Convert Conversion API
  slug: open-convertapi-conversion-api
- collection_type: open
  name: Convert Conversion File Server API
  slug: open-convertapi-file-server-api
- collection_type: open
  name: Convert Conversion User API
  slug: open-convertapi-user-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/convertapi/overview
- group: agent
  href: https://artifacts.apis.io/convertapi/agentic-access/convertapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/convertapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/convertapi/security/convertapi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/convertapi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/convertapi/security/convertapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convertapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/convertapi/authentication/convertapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convertapi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.convertapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.convertapi.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ConvertAPI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/convertapi
- group: company
  title: ''
  type: Blog
  url: https://www.convertapi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.convertapi.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.convertapi.com/
- group: other
  title: ''
  type: X
  url: https://x.com/ConvertAPI_
- group: commercial
  href: https://artifacts.apis.io/convertapi/plans/convertapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/convertapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/convertapi/rate-limits/convertapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/convertapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/convertapi/finops/convertapi-finops.yml
  title: ''
  type: FinOps
  url: finops/convertapi-finops.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.convertapi.com/changelog
- group: operate
  title: ''
  type: Support
  url: https://help.convertapi.com/
- group: other
  href: https://artifacts.apis.io/convertapi/compliance/convertapi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/convertapi-compliance.yml
created: '2026-06-13'
description: ConvertAPI is a file conversion REST API supporting over 200 file format conversions including PDF, Microsoft Office documents (Word, Excel, PowerPoint), images, audio, video, and e-book formats. The API provides batch processing via Conversion Workflows, asynchronous conversion, a Virtual File Server for managing files, and SDKs across 12 programming languages. The platform is ISO 27001 certified and HIPAA and GDPR compliant with a 99.95% uptime guarantee.
examples:
- key_count: 12
  name: ConvertAPI Examples
  slug: convertapi-examples
- key_count: 4
  name: Docx To Pdf Example
  slug: docx-to-pdf-example
finops:
- has_sources: true
  method: derived
  name: ConvertAPI Finops
  primary_unit: ''
  service_category: ''
  slug: convertapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/convertapi.png
json_schemas:
- name: ConversionRequest
  property_count: 324
  slug: conversion-request
- name: ConversionResponse
  property_count: 15
  slug: conversion-response
- name: error
  property_count: 2
  slug: error
- name: fileId
  property_count: 0
  slug: fileId
jsonld:
- class_count: 0
  name: Convertapi Context
  property_count: 0
  slug: convertapi
layout: provider
modified: '2026-06-13'
name: ConvertAPI
nav: Providers
network: true
overview: 'ConvertAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Conversion API, File Server API, and User API. Tagged areas include File Conversion, PDF, Documents, Image, and Audio.


  The ConvertAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ConvertAPI''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, support, and 13 more developer resources.'
plans:
- name: ConvertAPI Plans Pricing
  plan_count: 6
  slug: convertapi-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: ConvertAPI Rate Limits
  slug: convertapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ConvertAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: convertapi-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.39
  coverage:
    artifact_dirs: 26
    catalog_earned: 60.3
    catalog_earned_first_party: 12.0
    catalog_gap: 54.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 9.8
    contract_quality: 57.7
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/convertapi/convertapi-2026-06-20T174957.png
security:
- kind: authentication
  name: ConvertAPI Authentication
  slug: convertapi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ConvertAPI Domain Security
  slug: convertapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ConvertAPI Trust Center
  slug: convertapi-trust-center
  summary_line: ISO 27001
slug: convertapi
tags:
- File Conversion
- PDF
- Documents
- Image
- Audio
- Video
- Ebooks
- Office Documents
- Batch Processing
website: https://www.convertapi.com/
---
