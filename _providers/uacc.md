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
  href: https://artifacts.apis.io/uacc/hosts/uacc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uacc-hosts.yml
- group: other
  href: https://artifacts.apis.io/uacc/vendors/uacc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uacc-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.unitedautocredit.net/dealers/sign-up
- group: auth
  href: https://artifacts.apis.io/uacc/security/uacc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uacc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unitedautocredit.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.unitedautocredit.net/dealers
- group: docs
  title: ''
  type: Documentation
  url: https://www.unitedautocredit.net/about
- group: company
  title: ''
  type: Blog
  url: https://blog.unitedautocredit.net/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unitedautocredit.net/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unitedautocredit.net/online-privacy-policy
created: '2026-11-16'
description: United Auto Credit is a California‑based non‑prime automotive lender serving dealers and customers nationwide since 1996. It offers financing solutions with a focus on professional, courteous service, emphasizing innovation and community involvement. The company provides online account access, payment options, and resources for both consumers and dealers, aiming to help customers achieve financial success through flexible lending.
image: https://www.unitedautocredit.net/og-default.png
layout: provider
modified: '2026-11-16'
name: United Auto Credit
nav: Providers
network: true
overview: 'United Auto Credit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Auto, Lending, Non-prime, and California.


  United Auto Credit''s developer surface includes signup flow, documentation, engineering blog, and 7 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.06
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.1
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: United Auto Credit Domain Security
  slug: uacc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: uacc
tags:
- Finance
- Auto
- Lending
- Non-prime
- California
website: https://www.unitedautocredit.net/
---
