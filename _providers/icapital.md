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
  href: https://artifacts.apis.io/icapital/hosts/icapital-hosts.yml
  title: ''
  type: Hosts
  url: hosts/icapital-hosts.yml
- group: other
  href: https://artifacts.apis.io/icapital/vendors/icapital-vendors.yml
  title: ''
  type: Vendors
  url: vendors/icapital-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://icapital.com/terms-of-service/
- group: start
  title: ''
  type: SignUp
  url: https://icapital.com/tag/registered-funds/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://icapital.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://icapital.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://icapital.com/about-us/team/
- group: auth
  href: https://artifacts.apis.io/icapital/security/icapital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icapital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://icapital.com/
coverage:
  checked: '2026-12-03'
  detail: The provider's website https://icapital.com/ offers no public developer documentation or API specifications.
  evidence:
  - status: 200
    url: https://icapital.com/
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: iCapital provides a technology platform that enables wealth managers, asset managers and financial institutions to access, invest in, and manage alternative investments such as private equity, hedge funds, real estate, and annuities. The company offers a suite of solutions including data reporting, portfolio construction, identity verification, and distributed ledger technology to streamline the alternative investment lifecycle. Its platform serves institutional investors, families, family offices, and integration partners, delivering education, research, and compliance resources to facilitate private market investing.
image: https://icapital.com/wp-content/uploads/2024/07/hero-complete.webp
layout: provider
modified: '2026-12-03'
name: iCapital
nav: Providers
network: true
overview: 'iCapital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Investment, Alternative Assets, Wealth Management, and Platform.


  iCapital''s developer surface includes signup flow and 8 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 10.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/icapital/icapital-2026-12-08T215751.png
security:
- kind: domain-security
  name: iCapital Domain Security
  slug: icapital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: icapital
tags:
- Finance
- Investment
- Alternative Assets
- Wealth Management
- Platform
website: https://icapital.com/
---
