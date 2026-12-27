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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SMC3 provides LTL transportation pricing APIs as described on their LTL API page.
  name: LTL APIs
  slug: ltl-apis
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/smc3/well-known/smc3-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smc3-well-known.yml
- group: other
  href: https://artifacts.apis.io/smc3/hosts/smc3-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smc3-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smc3.com/terms-and-conditions.htm
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smc3.com/privacy-policy.htm
- group: auth
  href: https://artifacts.apis.io/smc3/security/smc3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smc3-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smc3.com/
coverage:
  checked: '2026-11-15'
  detail: The LTL API documentation is a JavaScript‑rendered page with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://smc3.com/ltl-api.htm
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: SMC3 provides technology solutions for LTL transportation pricing and logistics. Their platform offers a suite of products including CzarLite, RateWare, BatchMark, CarrierConnect, Bid$ense, and webRater, delivering dynamic pricing, rate management, and integration tools for shippers, carriers, and logistics service providers. The company’s website showcases product overviews, API access for LTL pricing data, integration options, and resources such as case studies, blogs, and a knowledge hub, reflecting a comprehensive approach to transportation intelligence and cost optimization.
layout: provider
modified: '2026-11-15'
name: SMC3
nav: Providers
network: true
overview: SMC3 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Transportation, and Pricing.
random_paper: 14
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.21
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SMC3 Domain Security
  slug: smc3-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smc3
tags:
- Company
- Logistics
- Transportation
- Pricing
website: https://smc3.com/
---
