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
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for MarsGeo tools, allowing programmatic access to SEO generators and bulk processing. Authentication via API key or Bearer token.
  name: MarsGeo API
  slug: marsgeo-api
- description: 'Mars LLC API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Mars LLC API
  slug: mars-cx-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/mars-cx/capabilities/mars-cx-capability-edges.yml
  title: Mars LLC Business Capability Map
  type: CapabilityMap
  url: capabilities/mars-cx-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/mars-cx/plans/mars-cx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mars-cx-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mars-cx/rules/mars-cx-rules.yml
  title: ''
  type: Spectral
  url: rules/mars-cx-rules.yml
- group: design
  href: https://artifacts.apis.io/mars-cx/json-ld/mars-cx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mars-cx-context.jsonld
- group: design
  href: https://artifacts.apis.io/mars-cx/vocabulary/mars-cx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mars-cx-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mars-cx/data-model/mars-cx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mars-cx-data-model.yml
- group: design
  href: https://artifacts.apis.io/mars-cx/conformance/mars-cx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mars-cx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mars-cx/llms/mars-cx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mars-cx-llms.txt
- group: other
  href: https://artifacts.apis.io/mars-cx/hosts/mars-cx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mars-cx-hosts.yml
- group: other
  href: https://artifacts.apis.io/mars-cx/vendors/mars-cx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mars-cx-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://mars.cx/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mars.cx/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://mars.cx/blog/google-search-console-setup
- group: auth
  href: https://artifacts.apis.io/mars-cx/security/mars-cx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mars-cx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mars.cx/
- group: commercial
  title: ''
  type: Pricing
  url: https://mars.cx/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://mars.cx/docs/api
- group: company
  title: ''
  type: Blog
  url: https://mars.cx/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mars.cx/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mars.cx/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://mars.cx/contact
coverage:
  checked: '2026-11-18'
  detail: API documentation is a JavaScript‑rendered Next.js page, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://mars.cx/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Mars LLC operates the MarsGeo platform offering free SEO tools, schema generators, and an MCP server for AI agents. The service provides over 160 browser‑based tools for generating technical SEO content, schema markup, and programmatic SEO via a REST API. MarsGeo targets developers, marketers, and AI applications seeking automated SEO optimization without signup, and offers paid plans for unlimited usage and bulk processing.
json_schemas:
- name: PostApiMcpRequest
  property_count: 4
  slug: mars-cx-post-api-mcp-request
- name: PostApiV1BulkRequest
  property_count: 2
  slug: mars-cx-post-api-v1-bulk-request
- name: PostApiV1BulkResponse
  property_count: 4
  slug: mars-cx-post-api-v1-bulk-response
- name: PostApiV1RunRequest
  property_count: 2
  slug: mars-cx-post-api-v1-run-request
jsonld:
- class_count: 4
  name: Mars Cx Context
  property_count: 10
  slug: mars-cx-context
layout: provider
modified: '2026-11-17'
name: Mars LLC
nav: Providers
network: true
overview: 'Mars LLC is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Tools, Artificial Intelligence, Marketing, and Free.


  The Mars LLC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mars LLC''s developer surface includes getting-started guide, pricing, documentation, engineering blog, support, and 16 more developer resources.'
plans:
- name: Mars LLC Plans Pricing
  plan_count: 3
  slug: mars-cx-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Mars LLC API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: mars-cx-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 34.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.21
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 37.2
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.2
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
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mars-cx/mars-cx-2026-12-08T230237.png
security:
- kind: domain-security
  name: Mars LLC Domain Security
  slug: mars-cx-domain-security
  summary_line: TLSv1.3
slug: mars-cx
tags:
- SEO
- Tools
- Artificial Intelligence
- Marketing
- Free
website: https://mars.cx/
---
