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
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cpgscout-ai/llms/cpgscout-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cpgscout-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/cpgscout-ai/well-known/cpgscout-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cpgscout-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cpgscout-ai/hosts/cpgscout-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cpgscout-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cpgscout.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://www.cpgscout.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cpgscout.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cpgscout.ai/pricing-and-promotion-analytics
- group: company
  title: ''
  type: Blog
  url: https://www.cpgscout.ai/blog
- group: auth
  href: https://artifacts.apis.io/cpgscout-ai/security/cpgscout-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cpgscout-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cpgscout.ai/
coverage:
  checked: '2026-12-15'
  detail: No public API documentation or machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 308
    url: https://cpgscout.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Scout provides AI‑driven workflows, analytics, and consulting that turn fragmented point‑of‑sale, syndicated, and retailer data into actionable forecasting, replenishment, ordering, and promotion insights for consumer packaged goods brands and retailers.
image: https://www.cpgscout.ai/images/shadow_scout_diamond.png
layout: provider
modified: '2026-12-14'
name: Scout
nav: Providers
network: true
overview: 'Scout is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, CPG Analytics, Retail forecasting, Replenishment, and Trade Promotion.


  Scout''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.04
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 13.0
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Scout Domain Security
  slug: cpgscout-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cpgscout-ai
tags:
- Artificial Intelligence
- CPG Analytics
- Retail forecasting
- Replenishment
- Trade Promotion
- Data Integration
website: https://cpgscout.ai/
---
