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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Draconic AI platform.
  name: Draconic AI API
  slug: draconic-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/draconic-ai/plans/draconic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/draconic-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/draconic-ai/llms/draconic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/draconic-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/draconic-ai/hosts/draconic-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/draconic-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/draconic-ai/vendors/draconic-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/draconic-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://draconic.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://draconic.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://draconic.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://draconic.ai/blog
- group: auth
  href: https://artifacts.apis.io/draconic-ai/security/draconic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/draconic-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://draconic.ai/
created: '2026-11-05'
description: Draconic AI is an AI‑native trading terminal that synthesizes over 176 market measurements into a single analytical view across live Indian, cryptocurrency and commodity markets. Founded in October 2023 in Bangalore, it offers traders clarity through conversational AI, real‑time data, and integrated charting tools.
image: https://draconic.ai/og-image.png
layout: provider
modified: '2026-11-05'
name: Draconic AI
nav: Providers
network: true
overview: 'Draconic AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Trading, Finance, and Platform.


  Draconic AI''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Draconic AI Plans Pricing
  plan_count: 3
  slug: draconic-ai-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 20.6
      score: 11.5
      weight: 0.15
    base: 17.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 15.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Draconic AI Domain Security
  slug: draconic-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: draconic-ai
tags:
- Company
- Artificial Intelligence
- Trading
- Finance
- Platform
website: https://draconic.ai/
---
