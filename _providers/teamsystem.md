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
artifact_total: 2
common:
- group: company
  title: ''
  type: Newsroom
  url: https://www.teamsystem.com:443/media/immagini/2548_z_agenda.jpg
- group: docs
  title: ''
  type: Documentation
  url: https://docs.teamsystem.com/
- group: auth
  href: https://artifacts.apis.io/teamsystem/security/teamsystem-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/teamsystem-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/teamsystem/well-known/teamsystem-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/teamsystem-security.txt
- group: agent
  href: https://artifacts.apis.io/teamsystem/well-known/teamsystem-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teamsystem-well-known.yml
- group: other
  href: https://artifacts.apis.io/teamsystem/hosts/teamsystem-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teamsystem-hosts.yml
- group: other
  href: https://artifacts.apis.io/teamsystem/vendors/teamsystem-vendors.yml
  title: ''
  type: Vendors
  url: vendors/teamsystem-vendors.yml
- group: auth
  href: https://artifacts.apis.io/teamsystem/security/teamsystem-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/teamsystem-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/teamsystem/security/teamsystem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamsystem-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teamsystem.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teamsystem.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.teamsystem.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.teamsystem.com/assistenza/
- group: company
  title: ''
  type: Partners
  url: https://www.teamsystem.com/partnership/
- group: other
  title: ''
  type: Leadership
  url: https://www.teamsystem.com/management/
coverage:
  checked: '2026-11-24'
  detail: TeamSystem's developer portal (development.teamsystem.com, also reached via developers.teamsystem.com) is a Backstage app that renders only 'Sign in using microsoft', and docs.teamsystem.com is a TeamSystem ID login page, so no API reference or contract is public.
  evidence:
  - status: 200
    url: https://development.teamsystem.com/
  - status: 200
    url: https://docs.teamsystem.com/
  - status: 404
    url: https://www.teamsystem.com/llms.txt
  reason: partner-login
  state: gated
created: '2026-11-24'
description: TeamSystem Group is an Italian provider of management software (ERP, accounting, payroll, invoicing, tax) and training services for companies, SMEs, professionals and associations, and owns brands such as Fatture in Cloud, Danea Easyfatt and Dipendenti in Cloud. Its developer portal at development.teamsystem.com is a Backstage instance behind Microsoft single sign-on, with no public API reference, OpenAPI, llms.txt or MCP surface found on its own hosts.
layout: provider
modified: '2026-11-24'
name: TeamSystem
nav: Providers
network: true
overview: 'TeamSystem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ERP, Accounting, Payroll, and E-Invoicing.


  TeamSystem''s developer surface includes documentation, support, and 13 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.45
      facet: regulatory
      mean: 18.8
      score: 28.5
      weight: 0.15
    base: 12.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.84
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TeamSystem Domain Security
  slug: teamsystem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TeamSystem Vulnerability Disclosure
  slug: teamsystem-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: teamsystem
tags:
- Company
- ERP
- Accounting
- Payroll
- E-Invoicing
- Italy
- Management Software
website: https://teamsystem.com/
---
