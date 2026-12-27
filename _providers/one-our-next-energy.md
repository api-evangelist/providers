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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/one-our-next-energy/hosts/one-our-next-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/one-our-next-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/one-our-next-energy/vendors/one-our-next-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/one-our-next-energy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://one.ai/terms-of-sale
- group: operate
  title: ''
  type: Support
  url: https://help.one.ai/support/home?logged_out=true
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://one.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://one.ai/news
- group: docs
  title: ''
  type: Documentation
  url: https://help.one.ai/
- group: auth
  href: https://artifacts.apis.io/one-our-next-energy/security/one-our-next-energy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/one-our-next-energy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/one-our-next-energy/security/one-our-next-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/one-our-next-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://one.ai
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://help.one.ai/mcp
  - status: 200
    url: https://one.ai
  - status: 200
    url: https://www.hiive.com/securities/one-our-next-energy-stock
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: One Our Next Energy is a private energy storage company listed on secondary markets. It appears on Clarity (formerly Hiive) as a tradable security, offering shares for investors. The company focuses on next‑generation battery technologies and aims to provide scalable storage solutions for renewable energy integration. Public information is limited to market listings and investor‑focused pages, with no dedicated corporate website identified.
image: https://www.datocms-assets.com/66155/1698886682-dsf0060_v2.jpg?auto=format&fit=max&w=1200
layout: provider
modified: '2026-12-17'
name: One Our Next Energy
nav: Providers
network: true
overview: 'One Our Next Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Storage, Battery, and Renewables.


  One Our Next Energy''s developer surface includes support, documentation, and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 13.2
      score: 19.1
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.32
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: One Our Next Energy Domain Security
  slug: one-our-next-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: One Our Next Energy Vulnerability Disclosure
  slug: one-our-next-energy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: one-our-next-energy
tags:
- Company
- Energy
- Storage
- Battery
- Renewables
website: https://one.ai
---
