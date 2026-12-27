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
    agent_skills: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/usprimerealty-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/usprimerealty-com/llms/usprimerealty-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usprimerealty-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/usprimerealty-com/well-known/usprimerealty-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usprimerealty-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usprimerealty-com/hosts/usprimerealty-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usprimerealty-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usprimerealty.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usprimerealty.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://usprimerealty.com/download-center/pricing-valuation-guide-florida/
- group: company
  title: ''
  type: Blog
  url: https://usprimerealty.com/blog/
- group: auth
  href: https://artifacts.apis.io/usprimerealty-com/security/usprimerealty-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usprimerealty-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usprimerealty.com/
coverage:
  checked: '2026-11-27'
  detail: The provider's website offers no machine‑readable API specification despite having public pages.
  evidence:
  - status: 200
    url: https://usprimerealty.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: U.S. Prime Realty, LLC is a Florida real estate brokerage founded in 2008, serving buyers, sellers, renters, investors, and property owners across Miami, Naples, Cape Coral, Fort Myers, Fort Lauderdale, Orlando, Tampa, Aventura, and surrounding Florida communities. They offer property listings, market insights, and personalized assistance for residential and commercial real estate transactions.
image: https://usprimerealty.com/wp-content/uploads/2025/08/US_Prime_Realty_Default-Logo_SEO-scaled.png
layout: provider
modified: '2026-11-27'
name: U.S. Prime Realty, LLC
nav: Providers
network: true
overview: 'U.S. Prime Realty, LLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Brokerage, Florida, Residential, and Commercial.


  U.S. Prime Realty, LLC''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 12.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.43
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 8.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: U.S. Prime Realty, LLC Domain Security
  slug: usprimerealty-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: usprimerealty-com
tags:
- Real Estate
- Brokerage
- Florida
- Residential
- Commercial
website: https://usprimerealty.com/
---
