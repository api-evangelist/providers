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
  href: https://artifacts.apis.io/banco-central-do-brasil/security/banco-central-do-brasil-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/banco-central-do-brasil-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/banco-central-do-brasil/hosts/banco-central-do-brasil-hosts.yml
  title: ''
  type: Hosts
  url: hosts/banco-central-do-brasil-hosts.yml
- group: auth
  href: https://artifacts.apis.io/banco-central-do-brasil/security/banco-central-do-brasil-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/banco-central-do-brasil-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/banco-central-do-brasil/security/banco-central-do-brasil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banco-central-do-brasil-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bcb.gov.br
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.bcb.gov.br
  reason: no-developer-program
  state: none
created: '2026-10-14'
description: Banco Central do Brasil (BCB) is the central bank of Brazil, responsible for ensuring price stability, overseeing the financial system, and promoting economic growth. It regulates monetary policy, supervises financial institutions, and provides a framework for payments and settlements. The BCB offers various public data APIs covering exchange rates, financial statistics, and regulatory information, supporting developers and researchers in accessing authoritative financial data.
image: https://www.bcb.gov.br/assets/img/bc_marca_bg.png
layout: provider
modified: '2026-10-14'
name: Banco Central do Brasil
nav: Providers
network: true
overview: Banco Central do Brasil is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Banking, Central Bank, and Brazil.
random_paper: 3
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 20.4
      score: 12.6
      weight: 0.15
    base: 6.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.89
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 4.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/banco-central-do-brasil/banco-central-do-brasil-2026-11-03T121527.png
security:
- kind: domain-security
  name: Banco Central do Brasil Domain Security
  slug: banco-central-do-brasil-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Banco Central do Brasil Vulnerability Disclosure
  slug: banco-central-do-brasil-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: banco-central-do-brasil
tags:
- Company
- Finance
- Banking
- Central Bank
- Brazil
website: https://www.bcb.gov.br
---
