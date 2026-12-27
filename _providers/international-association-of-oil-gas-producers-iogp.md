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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/international-association-of-oil-gas-producers-iogp/hosts/international-association-of-oil-gas-producers-iogp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/international-association-of-oil-gas-producers-iogp-hosts.yml
- group: other
  href: https://artifacts.apis.io/international-association-of-oil-gas-producers-iogp/vendors/international-association-of-oil-gas-producers-iogp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/international-association-of-oil-gas-producers-iogp-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.iogp.org/blog/news/register-now-for-egm-2019-kuala-lumpur/
- group: auth
  title: ''
  type: Security
  url: https://www.iogp.org/workstreams/safety/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iogp.org/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.iogp.org/blog/opinions/pricing-carbon-to-help-address-climate-change/
- group: company
  title: ''
  type: Newsroom
  url: https://www.iogp.org/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.iogp.org/blog/news/141216/
- group: auth
  href: https://artifacts.apis.io/international-association-of-oil-gas-producers-iogp/security/international-association-of-oil-gas-producers-iogp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/international-association-of-oil-gas-producers-iogp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.iogp.org/
- group: other
  href: https://artifacts.apis.io/international-association-of-oil-gas-producers-iogp/privacy/international-association-of-oil-gas-producers-iogp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/international-association-of-oil-gas-producers-iogp-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://www.iogp.org/
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: The International Association of Oil & Gas Producers (IOGP) is a global, not‑for‑profit organization that brings together leading oil and gas companies to promote safe, efficient and sustainable energy supply. IOGP provides a platform for collaboration, best‑practice development, and advocacy for a low‑carbon future, offering resources, research, and guidance to its members and the wider industry.
image: https://www.iogp.org/wp-content/uploads/2020/07/iogp_MC-1200.jpg
layout: provider
modified: '2026-10-26'
name: International Association of Oil & Gas Producers (IOGP)
nav: Providers
network: true
overview: 'International Association of Oil & Gas Producers (IOGP) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Oil and Gas, Non-Profit, and Collaboration.


  International Association of Oil & Gas Producers (IOGP)''s developer surface includes signup flow, pricing, engineering blog, and 8 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 13.2
      score: 9.7
      weight: 0.15
    base: 13.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.55
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/international-association-of-oil-gas-producers-iogp/international-association-of-oil-gas-producers-iogp-2026-11-03T133935.png
security:
- kind: domain-security
  name: International Association of Oil & Gas Producers (IOGP) Domain Security
  slug: international-association-of-oil-gas-producers-iogp-domain-security
  summary_line: TLSv1.3 · DMARC
slug: international-association-of-oil-gas-producers-iogp
tags:
- Company
- Energy
- Oil and Gas
- Non-Profit
- Collaboration
website: http://www.iogp.org/
---
