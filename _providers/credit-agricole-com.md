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
- description: PSD2 access-to-account APIs of the Crédit Agricole regional banks, offered through the Hall API DSP2 portal to licensed TPPs only; production host https://api.credit-agricole.fr and sandbox https://sa
  name: Crédit Agricole PSD2 (DSP2) API
  slug: cr-dit-agricole-psd2-dsp2
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/credit-agricole-com/well-known/credit-agricole-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/credit-agricole-com-security.txt
- group: agent
  href: https://artifacts.apis.io/credit-agricole-com/well-known/credit-agricole-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/credit-agricole-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/credit-agricole-com/hosts/credit-agricole-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/credit-agricole-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/credit-agricole-com/security/credit-agricole-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credit-agricole-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://credit-agricole.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.credit-agricole.fr/fr/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.credit-agricole.com/footer/mentions-legales
coverage:
  checked: '2026-11-24'
  detail: The Hall API DSP2 portal (developer.credit-agricole.fr) only lets ACPR-licensed TPPs register and subscribe; it publishes no public contract, and its advertised hosts api.credit-agricole.fr and sandbox-api.credit-agricole.fr answered 503 to an anonymous root GET.
  evidence:
  - status: 200
    url: https://developer.credit-agricole.fr/fr/
  - status: 200
    url: https://developer.credit-agricole.fr/fr/configuration/app-config.json
  - status: 503
    url: https://api.credit-agricole.fr/
  - status: 503
    url: https://sandbox-api.credit-agricole.fr/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: Crédit Agricole is a French cooperative banking group (Crédit Agricole S.A. and the regional banks, Caisses régionales). It publishes a PSD2 (DSP2) developer portal, the 'Hall API DSP2', exposing the regional banks' PSD2 APIs to licensed Third Party Payment Providers (TPPs) only; access requires an account and an authorisation from a national competent authority such as the ACPR.
layout: provider
modified: '2026-11-24'
name: Crédit Agricole
nav: Providers
network: true
overview: Crédit Agricole is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Financial Services, Open Banking, and PSD2.
random_paper: 2
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.66
      facet: regulatory
      mean: 20.4
      score: 9.3
      weight: 0.15
    base: 10.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.29
  coverage:
    artifact_dirs: 5
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 73.2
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
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Crédit Agricole Domain Security
  slug: credit-agricole-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: credit-agricole-com
tags:
- Company
- Banking
- Financial Services
- Open Banking
- PSD2
- France
website: https://credit-agricole.com/
---
