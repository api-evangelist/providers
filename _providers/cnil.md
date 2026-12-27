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
  href: https://artifacts.apis.io/cnil/hosts/cnil-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cnil-hosts.yml
- group: other
  href: https://artifacts.apis.io/cnil/vendors/cnil-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cnil-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cnil/security/cnil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cnil-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cnil.fr/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LINCnil
- group: company
  title: ''
  type: Blog
  url: https://linc.cnil.fr/
- group: operate
  title: ''
  type: Support
  url: https://cnil.fr/fr/saisir-la-cnil/nous-contacter
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cnil.fr/fr/donnees-personnelles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cnil.fr/fr/mentions-legales
coverage:
  checked: '2026-11-24'
  detail: CNIL publishes 16 open datasets on data.gouv.fr (0 data services) and open-source tools on GitHub (LINCnil), but no developer API, docs or published contract; services.cnil.fr /api/graphql and /mcp answer 403 to every request including the control.
  evidence:
  - status: 200
    url: https://cnil.fr/fr
  - status: 404
    url: https://cnil.fr/llms.txt
  - status: 403
    url: https://services.cnil.fr/api/graphql
  - status: 200
    url: https://www.data.gouv.fr/api/1/organizations/cnil/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: CNIL (Commission nationale de l'informatique et des libertés) is France's independent data protection authority, enforcing the GDPR and French data protection law. It publishes guidance, sanctions and open datasets (16 datasets on data.gouv.fr, no data services), and its LINC lab maintains open-source tools such as the PIA privacy impact assessment software and the GDPR developer guide on GitHub (LINCnil). No public developer API program was found.
layout: provider
modified: '2026-11-24'
name: CNIL
nav: Providers
network: true
overview: 'CNIL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Data Protection, Privacy, and GDPR.


  CNIL''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.3
      score: 10.7
      weight: 0.15
    base: 9.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.49
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 4.8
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
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CNIL Domain Security
  slug: cnil-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cnil
tags:
- Company
- Government
- Data Protection
- Privacy
- GDPR
- Regulator
- France
website: https://cnil.fr/
---
