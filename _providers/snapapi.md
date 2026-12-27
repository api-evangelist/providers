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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: SnapAPI Agentic Access
  operation_count: 6
  slug: snapapi-agentic-access
  summary_line: 6 operations · 5 acting
api_count: 1
apis:
- baseURL: https://snap.michaelcli.com
  baseurl_source: spec
  description: The Metadata API from SnapAPI — 1 operation(s) for metadata.
  name: SnapAPI Metadata API
  slug: snapapi-metadata-api
- baseURL: https://snap.michaelcli.com
  baseurl_source: spec
  description: The Pdf API from SnapAPI — 1 operation(s) for pdf.
  name: SnapAPI Pdf API
  slug: snapapi-pdf-api
- baseURL: https://snap.michaelcli.com
  baseurl_source: spec
  description: The Screenshot API from SnapAPI — 1 operation(s) for screenshot.
  name: SnapAPI Screenshot API
  slug: snapapi-screenshot-api
- baseURL: https://snap.michaelcli.com
  baseurl_source: spec
  description: The Signup API from SnapAPI — 1 operation(s) for signup.
  name: SnapAPI Signup API
  slug: snapapi-signup-api
- baseURL: https://snap.michaelcli.com
  baseurl_source: spec
  description: The Text API from SnapAPI — 1 operation(s) for text.
  name: SnapAPI Text API
  slug: snapapi-text-api
- baseURL: https://snap.michaelcli.com
  baseurl_source: spec
  description: The Usage API from SnapAPI — 1 operation(s) for usage.
  name: SnapAPI Usage API
  slug: snapapi-usage-api
artifact_total: 33
collections:
- collection_type: open
  name: Snap Metadata API
  slug: open-snapapi-metadata-api
- collection_type: open
  name: Snap Metadata Pdf API
  slug: open-snapapi-pdf-api
- collection_type: open
  name: Snap Metadata Screenshot API
  slug: open-snapapi-screenshot-api
- collection_type: open
  name: Snap Metadata Signup API
  slug: open-snapapi-signup-api
- collection_type: open
  name: Snap Metadata Text API
  slug: open-snapapi-text-api
- collection_type: open
  name: Snap Metadata Usage API
  slug: open-snapapi-usage-api
- collection_type: open
  name: SnapAPI
  slug: open-snapapi
common:
- group: commercial
  href: https://artifacts.apis.io/snapapi/plans/snapapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snapapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/snapapi/rate-limits/snapapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/snapapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/snapapi/finops/snapapi-finops.yml
  title: ''
  type: FinOps
  url: finops/snapapi-finops.yml
- group: other
  href: https://artifacts.apis.io/snapapi/capabilities/snapapi-capability-edges.yml
  title: SnapAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/snapapi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/snapapi/agentic-access/snapapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snapapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/snapapi/security/snapapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snapapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/snapapi/authentication/snapapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snapapi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://snap.michaelcli.com
- group: docs
  title: ''
  type: Documentation
  url: https://snap.michaelcli.com
- group: docs
  title: ''
  type: OpenAPI
  url: https://snap.michaelcli.com/openapi.json
- group: start
  title: ''
  type: Signup
  url: https://snap.michaelcli.com/api/signup
- group: company
  title: ''
  type: Blog
  url: https://snap.michaelcli.com/blog/building-screenshot-api.html
created: '2026-05-27'
description: REST API for website screenshots, metadata extraction, text extraction, and PDF generation. Powered by headless Chromium. Free tier with 50 requests/month, no credit card required. API key issued via self-service signup.
examples:
- key_count: 2
  name: SnapAPI Metadata Example
  slug: snapapi-metadata-example
- key_count: 2
  name: SnapAPI Pdf Example
  slug: snapapi-pdf-example
- key_count: 2
  name: SnapAPI Screenshot Example
  slug: snapapi-screenshot-example
- key_count: 2
  name: SnapAPI Signup Example
  slug: snapapi-signup-example
- key_count: 2
  name: SnapAPI Text Example
  slug: snapapi-text-example
finops:
- has_sources: false
  method: generated
  name: SnapAPI Finops
  primary_unit: request
  service_category: API
  slug: snapapi-finops
  template: true
image: https://snap.michaelcli.com/favicon.ico
json_schemas:
- name: SnapAPI Metadata
  property_count: 2
  slug: snapapi-metadata
- name: SnapAPI PDF Request
  property_count: 3
  slug: snapapi-pdf-request
- name: SnapAPI Screenshot Request
  property_count: 5
  slug: snapapi-screenshot-request
- name: SnapAPI Screenshot Response
  property_count: 3
  slug: snapapi-screenshot-response
- name: SnapAPI Text Extraction Response
  property_count: 2
  slug: snapapi-text
- name: SnapAPI Usage
  property_count: 4
  slug: snapapi-usage
jsonld:
- class_count: 0
  name: Snapapi Context
  property_count: 9
  slug: snapapi-context
layout: provider
modified: '2026-05-27'
name: SnapAPI
nav: Providers
network: true
overview: 'SnapAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Metadata API, Pdf API, Screenshot API, and 3 more. Tagged areas include Screenshots, Website Screenshots, Metadata Extraction, Text Extraction, and PDF Generation.


  The SnapAPI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SnapAPI''s developer surface includes authentication, documentation, signup flow, engineering blog, and 8 more developer resources.'
plans:
- name: SnapAPI Plans Pricing
  plan_count: 5
  slug: snapapi-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: SnapAPI Rate Limits
  slug: snapapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SnapAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: snapapi-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: SnapAPI API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 2
    warn: 6
  slug: snapapi-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.3
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 59.7
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/snapapi/snapapi-2026-06-20T194100.png
security:
- kind: authentication
  name: SnapAPI Authentication
  slug: snapapi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SnapAPI Domain Security
  slug: snapapi-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: snapapi
tags:
- Screenshots
- Website Screenshots
- Metadata Extraction
- Text Extraction
- PDF Generation
- Headless Chromium
- Web Scraping
- Developer Tools
- REST
website: https://snap.michaelcli.com
---
