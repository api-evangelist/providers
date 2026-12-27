---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI-powered video generation API for product catalogs
  name: Quelta AI API
  slug: quelta-ai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/quelta-ai/llms/quelta-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quelta-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/quelta-ai/well-known/quelta-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quelta-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/quelta-ai/hosts/quelta-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quelta-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/quelta-ai/vendors/quelta-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quelta-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quelta.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quelta.ai/privacy/
- group: company
  title: ''
  type: Blog
  url: https://quelta.ai/blog/
- group: auth
  href: https://artifacts.apis.io/quelta-ai/security/quelta-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quelta-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quelta.ai/
coverage:
  checked: '2026-11-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discovered despite probing the API host and docs.
  evidence:
  - status: DNS resolution failed
    url: https://api.quelta.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Quelta provides AI-powered video generation for product catalogs, enabling D2C sellers, marketplaces, agencies, and advertisers to create product-accurate videos at scale. Their technology builds 3D models of each product to ensure consistent size, shape, color, and detail across all video frames, offering tools for visibility checking, ad review, and catalog scanning.
image: https://quelta.ai/og-en.jpg
layout: provider
modified: '2026-11-22'
name: Quelta
nav: Providers
network: true
overview: 'Quelta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Video, Product Catalog, Direct to Consumer, Marketplace, and Agency.


  Quelta''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 10.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quelta Domain Security
  slug: quelta-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quelta-ai
tags:
- AI Video
- Product Catalog
- Direct to Consumer
- Marketplace
- Agency
website: https://quelta.ai/
---
