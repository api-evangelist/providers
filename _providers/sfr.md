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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/sfr/security/sfr-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sfr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sfr/well-known/sfr-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sfr-www-security.txt
- group: auth
  href: https://artifacts.apis.io/sfr/well-known/sfr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sfr-security.txt
- group: auth
  href: https://artifacts.apis.io/sfr/well-known/sfr-assistance-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sfr-assistance-security.txt
- group: agent
  href: https://artifacts.apis.io/sfr/well-known/sfr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sfr-well-known.yml
- group: other
  href: https://artifacts.apis.io/sfr/hosts/sfr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sfr-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sfr/security/sfr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sfr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sfr/security/sfr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sfr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sfr.fr/
- group: company
  title: SFR Business
  type: Website
  url: https://www.sfrbusiness.fr/
- group: operate
  title: ''
  type: Support
  url: https://assistance.sfr.fr/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sfr.fr/politique-de-protection-des-donnees-personnelles.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sfr.fr/mentions-legales.html
coverage:
  checked: '2026-11-24'
  detail: 'SFR (Altice France) publishes no developer portal or API docs: developer.sfr.fr and developers.sfr.fr do not resolve, the sfr.fr and sfrbusiness.fr sites link no API pages, and api.sfr.fr (observed, undocumented) answers only a 500 JSON error at its root.'
  evidence:
  - status: 200
    url: https://www.sfr.fr/
  - status: 200
    url: https://www.sfrbusiness.fr/
  - status: 0
    url: https://developer.sfr.fr/
  - status: 500
    url: https://api.sfr.fr/
  - status: 404
    url: https://www.sfr.fr/llms.txt
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: SFR (Société française du radiotéléphone) is a French telecommunications operator, part of the Altice France group, selling consumer fibre/ADSL broadband, 4G/5G mobile plans, landline and TV at sfr.fr, and connectivity, telephony and cloud services for companies through SFR Business (sfrbusiness.fr). An SFR product marketer for business messaging and digital identity spoke at apidays Paris 2025, but SFR publishes no public developer portal, API documentation or machine-readable API contract.
layout: provider
modified: '2026-11-24'
name: SFR
nav: Providers
network: true
overview: 'SFR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Mobile, Broadband, and France.


  SFR''s developer surface includes support and 12 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 20.4
      score: 18.7
      weight: 0.15
    base: 11.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.86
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SFR Domain Security
  slug: sfr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SFR Vulnerability Disclosure
  slug: sfr-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sfr
tags:
- Company
- Telecommunications
- Mobile
- Broadband
- France
- Internet Service Provider
website: https://www.sfr.fr/
---
