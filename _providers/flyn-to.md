---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Machine Control Protocol (MCP) providing tool operations for Flyn link management.
  name: Flyn MCP
  slug: flyn-mcp
- description: 'Flyn API as documented publicly: 31 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Flyn API
  slug: flyn-to-api
artifact_total: 15
asyncapis:
- description: ''
  name: Flyn To Webhooks
  slug: flyn-to-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/flyn-to/rate-limits/flyn-to-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flyn-to-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flyn-to/plans/flyn-to-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flyn-to-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flyn-to/rules/flyn-to-rules.yml
  title: ''
  type: Spectral
  url: rules/flyn-to-rules.yml
- group: design
  href: https://artifacts.apis.io/flyn-to/json-ld/flyn-to-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flyn-to-context.jsonld
- group: design
  href: https://artifacts.apis.io/flyn-to/vocabulary/flyn-to-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flyn-to-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flyn-to/asyncapi/flyn-to-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/flyn-to-webhooks.yml
- group: design
  href: https://artifacts.apis.io/flyn-to/data-model/flyn-to-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flyn-to-data-model.yml
- group: auth
  href: https://artifacts.apis.io/flyn-to/authentication/flyn-to-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flyn-to-authentication.yml
- group: design
  href: https://artifacts.apis.io/flyn-to/conformance/flyn-to-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flyn-to-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flyn-to/llms/flyn-to-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flyn-to-llms.txt
- group: agent
  href: https://artifacts.apis.io/flyn-to/well-known/flyn-to-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flyn-to-well-known.yml
- group: other
  href: https://artifacts.apis.io/flyn-to/hosts/flyn-to-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flyn-to-hosts.yml
- group: other
  href: https://artifacts.apis.io/flyn-to/vendors/flyn-to-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flyn-to-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flyn.to/terms
- group: operate
  title: ''
  type: Support
  url: https://www.flyn.to/help
- group: operate
  title: ''
  type: StatusPage
  url: https://www.flyn.to/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flyn.to/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.flyn.to/pricing
- group: start
  title: ''
  type: Login
  url: https://www.flyn.to/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.flyn.to/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.flyn.to/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.flyn.to/blog/qr-codes-for-restaurant-menus
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.example.com/hooks/flyn
- group: docs
  title: ''
  type: APIReference
  url: https://www.flyn.to/docs
- group: auth
  href: https://artifacts.apis.io/flyn-to/security/flyn-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flyn-to-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flyn.to/
created: '2026-11-08'
description: 'Flyn is the #1 Bitly alternative for modern marketing teams, offering branded short links, real‑time click analytics, QR code generation and custom domains at a fraction of the cost. It provides a free plan with 25 links/month and paid tiers with unlimited links, advanced analytics, and team collaboration features.'
image: https://www.flyn.to/opengraph-image?0a916d8ae00c5d07
json_schemas:
- name: PostApiDomainsAddResponse
  property_count: 8
  slug: flyn-to-post-api-domains-add-response
- name: PostApiDomainsResponse
  property_count: 8
  slug: flyn-to-post-api-domains-response
- name: PostApiLinksBulkCreateRequest
  property_count: 3
  slug: flyn-to-post-api-links-bulk-create-request
- name: PostApiLinksBulkCreateResponse
  property_count: 3
  slug: flyn-to-post-api-links-bulk-create-response
- name: PostApiQrRequest
  property_count: 10
  slug: flyn-to-post-api-qr-request
- name: PostApiQrResponse
  property_count: 5
  slug: flyn-to-post-api-qr-response
jsonld:
- class_count: 20
  name: Flyn To Context
  property_count: 38
  slug: flyn-to-context
layout: provider
modified: '2026-11-08'
name: Flyn
nav: Providers
network: true
overview: 'Flyn is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Link Shortener, URL analytics, branded domains, QR Codes, and Team workspaces.


  The Flyn catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Flyn''s developer surface includes authentication, support, pricing, changelog, engineering blog, getting-started guide, API reference, and 19 more developer resources.'
plans:
- name: Flyn Plans Pricing
  plan_count: 3
  slug: flyn-to-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 23
  name: Flyn Rate Limits
  slug: flyn-to-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Flyn API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: flyn-to-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 48.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.71
  coverage:
    artifact_dirs: 23
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 32.9
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 64.3
  previous_composite: 48.7
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flyn-to/flyn-to-2026-12-08T210236.png
security:
- kind: authentication
  name: Flyn Authentication
  slug: flyn-to-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Flyn Domain Security
  slug: flyn-to-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flyn-to
tags:
- Link Shortener
- URL analytics
- branded domains
- QR Codes
- Team workspaces
- A/B Testing
- Developer Tools
website: https://flyn.to/
---
