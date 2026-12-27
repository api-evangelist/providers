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
    agentic_commerce: self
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/sbilife-co/well-known/sbilife-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sbilife-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/sbilife-co/hosts/sbilife-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sbilife-co-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sbilife.co.in/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sbilife.co.in/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://smartadvisor.sbilife.co.in/Login/login.html
- group: docs
  title: ''
  type: Documentation
  url: https://dev.sbilife.co.in/
- group: auth
  href: https://artifacts.apis.io/sbilife-co/security/sbilife-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sbilife-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sbilife.co.in
coverage:
  checked: '2026-12-14'
  detail: Developer portal at https://dev.sbilife.co.in/ returns a Jenkins login page, no machine‑readable API documentation is available.
  evidence:
  - status: 200
    url: https://dev.sbilife.co.in/
  reason: partner-login
  state: gated
created: '2026-12-14'
description: SBI Life Insurance, operating under the brand SBI Life, is a leading Indian life insurance provider offering a wide range of protection, savings, retirement, health, and corporate insurance solutions. Established in 2000 and regulated by IRDAI since 2001, the company focuses on customer‑centric services, digital innovation, and transparent claims handling to secure financial futures for individuals, families, and institutions across India.
layout: provider
modified: '2026-12-14'
name: SBI Life Insurance
nav: Providers
network: true
overview: 'SBI Life Insurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, life, Finance, India, and Financial Services.


  SBI Life Insurance''s developer surface includes documentation and 7 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 16.6
      score: 16.7
      weight: 0.15
    base: 11.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.88
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SBI Life Insurance Domain Security
  slug: sbilife-co-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sbilife-co
tags:
- Insurance
- life
- Finance
- India
- Financial Services
website: https://sbilife.co.in
---
