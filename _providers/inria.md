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
  href: https://artifacts.apis.io/inria/hosts/inria-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inria-hosts.yml
- group: auth
  href: https://artifacts.apis.io/inria/security/inria-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inria-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inria.fr/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inria
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iww.inria.fr/mentionslegales/politique-de-confidentialite/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iww.inria.fr/mentionslegales/CGU/
coverage:
  checked: '2026-11-24'
  detail: Inria's site links no API or developer portal, api.inria.fr does not resolve, and its only machine surface is a self-hosted GitLab whose API answers 401 anonymously.
  evidence:
  - status: 200
    url: https://inria.fr/
  - status: 0
    url: https://api.inria.fr/
  - status: 401
    url: https://gitlab.inria.fr/api/v4/version
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Inria (Institut national de recherche en sciences et technologies du numérique) is the French national research institute for digital science and technology, running research teams across France in computer science and applied mathematics. It publishes research software through its GitHub organization and a self-hosted GitLab instance, but operates no public developer program or documented API of its own.
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-11-24'
name: Inria
nav: Providers
network: true
overview: Inria is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research, Computer Science, Public Sector, and France.
random_paper: 11
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.56
      facet: regulatory
      mean: 13.3
      score: 9.6
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.29
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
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
  previous_composite: 8.3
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
screenshot: https://apis.io/screenshots/inria/inria-2026-12-08T220708.png
security:
- kind: domain-security
  name: Inria Domain Security
  slug: inria-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inria
tags:
- Company
- Research
- Computer Science
- Public Sector
- France
- Open Source
website: https://inria.fr/
---
