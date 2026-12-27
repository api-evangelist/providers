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
api_count: 1
apis:
- description: myZoi provides payroll and digital wallet APIs for employers and employees.
  name: myZoi API
  slug: myzoi-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/myzoi/llms/myzoi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myzoi-llms.txt
- group: other
  href: https://artifacts.apis.io/myzoi/hosts/myzoi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myzoi-hosts.yml
- group: other
  href: https://artifacts.apis.io/myzoi/vendors/myzoi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myzoi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myzoi.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myzoi.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://myzoi.com/media
- group: other
  title: ''
  type: Leadership
  url: https://myzoi.com/about/team
- group: company
  title: ''
  type: Blog
  url: https://myzoi.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MyZoi
- group: auth
  href: https://artifacts.apis.io/myzoi/security/myzoi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myzoi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myzoi.com
coverage:
  checked: '2026-12-14'
  detail: OpenAPI spec request to https://api.myzoi.com/openapi.json returned 403 Missing Authentication Token, indicating the API is behind authentication.
  evidence:
  - status: 403
    url: https://api.myzoi.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-14'
description: myZoi is a CBUAE‑licensed digital payroll and salary wallet platform operating in the United Arab Emirates. It enables employers to pay salaries electronically and provides workers with a secure wallet to receive wages and remit money to their home countries. The service emphasizes compliance with UAE financial regulations, offers multi‑language support, and integrates with local banks for seamless fund transfers.
layout: provider
modified: '2026-12-14'
name: myZoi
nav: Providers
network: true
overview: 'myZoi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payroll, Digital Wallet, United Arab Emirates, and Fintech.


  myZoi''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 18.8
      score: 11.6
      weight: 0.15
    base: 10.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.83
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: myZoi Domain Security
  slug: myzoi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: myzoi
tags:
- Company
- Payroll
- Digital Wallet
- United Arab Emirates
- Fintech
website: https://myzoi.com
---
