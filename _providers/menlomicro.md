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
  href: https://artifacts.apis.io/menlomicro/hosts/menlomicro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/menlomicro-hosts.yml
- group: other
  href: https://artifacts.apis.io/menlomicro/vendors/menlomicro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/menlomicro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://menlomicro.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://menlomicro.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://menlomicro.com/newsroom/news
- group: company
  title: ''
  type: Blog
  url: https://menlomicro.com/newsroom/blog
- group: auth
  href: https://artifacts.apis.io/menlomicro/security/menlomicro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/menlomicro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/menlomicro/security/menlomicro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/menlomicro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://menlomicro.com
coverage:
  checked: '2026-12-16'
  detail: Menlomicro provides hardware products and does not expose a public API surface.
  evidence:
  - status: 404
    url: https://api.menlomicro.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-15'
description: Menlomicro, operating under the brand Menlo Microsystems, specializes in high‑power RF MEMS switch design and fabrication for applications such as 5G communications, aerospace, defense, and test & measurement. The company offers a portfolio of RF switches, high‑speed loopback solutions, cryogenic and quantum switches, and power management products. It serves customers worldwide through authorized distributors and provides technical resources, webinars, and whitepapers to support engineering development.
image: https://menlomicro.com/images/general/Performance.jpg
layout: provider
modified: '2026-12-15'
name: Menlomicro
nav: Providers
network: true
overview: 'Menlomicro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, RF, MEMS, Switches, and 5G.


  Menlomicro''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 15.1
      score: 22.7
      weight: 0.15
    base: 10.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.24
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Menlomicro Domain Security
  slug: menlomicro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Menlomicro Vulnerability Disclosure
  slug: menlomicro-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: menlomicro
tags:
- Company
- RF
- MEMS
- Switches
- 5G
- Aerospace
website: https://menlomicro.com
---
