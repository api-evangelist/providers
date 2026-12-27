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
    operation_distinctiveness: na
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
  score: 27.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Epox API provides endpoints for generating product visuals and managing assets. Documentation is at https://docs.epox.ai/.
  name: Epox API
  slug: epox-api
- baseURL: https://app.epox.ai
  baseurl_source: declared
  description: 'Epox API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Epox API
  slug: epox-ai-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/epox-ai/plans/epox-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epox-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/epox-ai/rules/epox-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/epox-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/epox-ai/json-ld/epox-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/epox-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/epox-ai/vocabulary/epox-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/epox-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/epox-ai/data-model/epox-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/epox-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/epox-ai/conventions/epox-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/epox-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/epox-ai/conformance/epox-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/epox-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/epox-ai/llms/epox-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epox-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/epox-ai/well-known/epox-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/epox-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/epox-ai/hosts/epox-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epox-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/epox-ai/vendors/epox-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epox-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.epox.ai/docs/getting-started/first-visual
- group: auth
  href: https://artifacts.apis.io/epox-ai/security/epox-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epox-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.epox.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.epox.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.epox.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.epox.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.epox.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.epox.ai/api/mcp
  - status: 200
    url: https://epox.ai/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: Epox is an AI platform that generates studio‑grade product visuals at scale for ecommerce brands. It lets users create on‑brand photos, videos, and lifestyle scenes in batch, then publish directly to Shopify, WooCommerce or other stores. The service automates visual content creation, reducing time and cost while maintaining brand consistency across product catalogs.
image: https://www.epox.ai/favicon.svg
json_schemas:
- name: PostApiMcpRequest
  property_count: 4
  slug: epox-ai-post-api-mcp-request
jsonld:
- class_count: 1
  name: Epox Ai Context
  property_count: 4
  slug: epox-ai-context
layout: provider
modified: '2026-11-07'
name: Epox
nav: Providers
network: true
overview: 'Epox is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, E-Commerce, Visuals, Automation, and Platform.


  The Epox catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Epox''s developer surface includes getting-started guide, documentation, pricing, and 15 more developer resources.'
plans:
- name: Epox Plans Pricing
  plan_count: 4
  slug: epox-ai-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Epox API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: epox-ai-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 28.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.27
  coverage:
    artifact_dirs: 17
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Epox Domain Security
  slug: epox-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: epox-ai
tags:
- Artificial Intelligence
- E-Commerce
- Visuals
- Automation
- Platform
website: https://www.epox.ai/
---
