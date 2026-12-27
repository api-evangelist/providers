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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for accessing Medprice AI pricing data via MCP endpoint.
  name: Medprice AI API
  slug: medprice-ai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/medprice-ai/llms/medprice-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medprice-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/medprice-ai/well-known/medprice-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medprice-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/medprice-ai/hosts/medprice-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medprice-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/medprice-ai/vendors/medprice-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medprice-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/medprice-ai/security/medprice-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medprice-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medprice.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medprice.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medprice.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://medprice.ai/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://medprice.ai/llms.txt
created: '2026-11-18'
description: Medprice AI provides bulk hospital pricing data through an AI assistant, covering over 3,100 hospitals nationwide. Users can query procedure codes and see payer‑specific negotiated rates, enabling transparent cost comparisons across insurers. The platform offers an LLM‑powered interface for easy natural‑language queries, a developer API for integration, and detailed documentation on data access, privacy, and terms of service. Founded in 2024, Medprice AI aims to illuminate medical markets and improve price transparency for patients, providers, and payers.
image: https://medprice.ai/opengraph-image?178809dc2634cfc6
layout: provider
modified: '2026-11-18'
name: Medprice AI
nav: Providers
network: true
overview: 'Medprice AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Data, Hospital Pricing, AI Assistant, MCP Server, and Charge Data.


  Medprice AI''s developer surface includes documentation, API reference, and 8 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 13.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.31
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medprice-ai/medprice-ai-2026-12-08T230614.png
security:
- kind: domain-security
  name: Medprice AI Domain Security
  slug: medprice-ai-domain-security
  summary_line: TLSv1.3
slug: medprice-ai
tags:
- Medical Data
- Hospital Pricing
- AI Assistant
- MCP Server
- Charge Data
- Payer Rates
website: https://medprice.ai/
---
