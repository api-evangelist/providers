---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Kordi exposes billing state through a standard MCP server and a REST provisioning API.
  name: Kordi API
  slug: kordi
- description: 'Kordi API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-14); not the provider''s own document.'
  name: Kordi API
  slug: kordiapp-com-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/kordiapp-com/plans/kordiapp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kordiapp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kordiapp-com/rules/kordiapp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kordiapp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kordiapp-com/json-ld/kordiapp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kordiapp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kordiapp-com/vocabulary/kordiapp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kordiapp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kordiapp-com/data-model/kordiapp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kordiapp-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kordiapp-com/conformance/kordiapp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kordiapp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kordiapp-com/well-known/kordiapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kordiapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kordiapp-com/hosts/kordiapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kordiapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kordiapp-com/vendors/kordiapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kordiapp-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://kordiapp.com/help
- group: auth
  href: https://artifacts.apis.io/kordiapp-com/security/kordiapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kordiapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kordiapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kordiapp.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://kordiapp.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://kordiapp.com/start
- group: commercial
  title: ''
  type: Pricing
  url: https://kordiapp.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kordiapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kordiapp.com/privacy
coverage:
  checked: '2026-11-14'
  detail: Developer documentation is HTML with no machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://kordiapp.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: Kordi provides a subscription concierge service that helps users monitor and manage their recurring subscriptions. The platform tracks subscription costs, renewal dates, and usage, offering alerts before charges occur. It integrates with popular streaming services and allows users to view all subscriptions in one place, aiming to reduce waste and simplify budgeting without requiring bank connections.
image: https://kordiapp.com/media/og-image.png
json_schemas:
- name: PostApiGuestIngestRequest
  property_count: 3
  slug: kordiapp-com-post-api-guest-ingest-request
- name: PostApiGuestIngestResponse
  property_count: 1
  slug: kordiapp-com-post-api-guest-ingest-response
- name: PostMcpRequest
  property_count: 4
  slug: kordiapp-com-post-mcp-request
jsonld:
- class_count: 3
  name: Kordiapp Com Context
  property_count: 8
  slug: kordiapp-com-context
layout: provider
modified: '2026-11-13'
name: Kordi
nav: Providers
network: true
overview: 'Kordi is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Streaming Services, Trial Tracking, API Platform, and Entertainment Recommendations.


  The Kordi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kordi''s developer surface includes support, documentation, API reference, getting-started guide, pricing, and 13 more developer resources.'
plans:
- name: Kordi Plans Pricing
  plan_count: 1
  slug: kordiapp-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Kordi API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: kordiapp-com-rules
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 25.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.14
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 8.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/kordiapp-com/kordiapp-com-2026-12-08T223343.png
security:
- kind: domain-security
  name: Kordi Domain Security
  slug: kordiapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kordiapp-com
tags:
- Streaming Services
- Trial Tracking
- API Platform
- Entertainment Recommendations
website: https://kordiapp.com/
---
