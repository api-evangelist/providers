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
  href: https://artifacts.apis.io/inno3/hosts/inno3-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inno3-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inno3
- group: auth
  href: https://artifacts.apis.io/inno3/security/inno3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inno3-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inno3.fr/
- group: company
  title: ''
  type: Blog
  url: https://inno3.fr/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inno3.fr/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inno3.fr/politique-confidentialite-inno3/
- group: operate
  title: ''
  type: Support
  url: https://inno3.fr/contact/
coverage:
  checked: '2026-11-24'
  detail: inno3.fr is a WordPress marketing site for an open-source compliance and digital-commons consultancy with no developer docs, llms.txt or API host (api.inno3.fr does not resolve).
  evidence:
  - status: 200
    url: https://inno3.fr/
  - status: 404
    url: https://inno3.fr/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-11-24'
description: 'inno³ (inno3 SAS) is a French consulting firm, founded in 2011, specialising in open models: open source compliance (Cyber Resilience Act, AI Act, NIS2), open source governance, software supply-chain transparency, digital commons, open data and open science, offering advisory, studies and training. It publishes no public developer API.'
image: https://inno3.fr/wp-content/uploads/2022/07/cropped-Logo_HD-192x192.png
layout: provider
modified: '2026-11-24'
name: inno³
nav: Providers
network: true
overview: 'inno³ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Open Source, Compliance, and Digital Commons.


  inno³''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.56
      facet: regulatory
      mean: 13.3
      score: 9.6
      weight: 0.15
    base: 10.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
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
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inno3/inno3-2026-12-08T220635.png
security:
- kind: domain-security
  name: inno³ Domain Security
  slug: inno3-domain-security
  summary_line: TLSv1.2 · DMARC
slug: inno3
tags:
- Company
- Consulting
- Open Source
- Compliance
- Digital Commons
- Open Data
- France
website: https://inno3.fr/
---
