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
  href: https://artifacts.apis.io/afas/well-known/afas-afas-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/afas-afas-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.afas.nl/portal-bedrijfspagina/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/afas/well-known/afas-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/afas-www-security.txt
- group: auth
  href: https://artifacts.apis.io/afas/well-known/afas-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/afas-security.txt
- group: agent
  href: https://artifacts.apis.io/afas/well-known/afas-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/afas-well-known.yml
- group: other
  href: https://artifacts.apis.io/afas/hosts/afas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/afas-hosts.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://www.afas.nl/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://www.afas.nl/media-pers/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.afas.nl/blog
- group: start
  href: https://artifacts.apis.io/afas/help/NL/SE/Inv_Setup_EInv_SetPref.htm
  title: ''
  type: GettingStarted
  url: /help/NL/SE/Inv_Setup_EInv_SetPref.htm
- group: docs
  title: ''
  type: Documentation
  url: https://help.afas.nl/
- group: auth
  href: https://artifacts.apis.io/afas/security/afas-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/afas-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/afas/security/afas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/afas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://afas.nl/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://afas.nl/
  reason: no-developer-program
  state: none
created: '2026-10-27'
description: AFAS Software provides enterprise software solutions for HR, payroll, finance, and ERP, serving over 14,000 organizations in the Netherlands and beyond. Their platform integrates various business processes into a single system, enabling companies to streamline operations, improve employee satisfaction, and focus on core activities. AFAS emphasizes a unified approach to managing HR, finance, CRM, and project management, delivering cloud‑based and on‑premise options tailored to diverse business needs.
image: https://www.afas.nl/portal-product/afas-software-inspireert-beter-ondernemen/social%20media.jpg
layout: provider
modified: '2026-10-27'
name: AFAS Software
nav: Providers
network: true
overview: 'AFAS Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Payroll, ERP, and Software.


  AFAS Software''s developer surface includes engineering blog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.32
      facet: regulatory
      mean: 18.8
      score: 16.7
      weight: 0.15
    base: 12.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.27
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/afas/afas-2026-11-03T120333.png
security:
- kind: domain-security
  name: AFAS Software Domain Security
  slug: afas-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AFAS Software Vulnerability Disclosure
  slug: afas-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: afas
tags:
- Company
- Human Resources
- Payroll
- ERP
- Software
- Netherlands
website: https://afas.nl/
---
