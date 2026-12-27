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
  href: https://artifacts.apis.io/genci/hosts/genci-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genci-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://genci.fr/en/news/flight-bumblebee
- group: auth
  href: https://artifacts.apis.io/genci/security/genci-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genci-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genci.fr/
- group: company
  title: ''
  type: Blog
  url: https://www.genci.fr/actualites
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.genci.fr/mentions-legales-et-conditions-dutilisation
- group: start
  title: ''
  type: Login
  url: https://support.genci.fr/
- group: operate
  title: ''
  type: Contact
  url: https://www.genci.fr/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/genci
coverage:
  checked: '2026-11-24'
  detail: GENCI is the French national HPC agency; genci.fr is an informational Drupal site with no developer docs, llms.txt or API contract, and support.genci.fr is a login-only portal for allocated researchers.
  evidence:
  - status: 200
    url: https://www.genci.fr/
  - status: 200
    url: https://support.genci.fr/
  - status: 404
    url: https://www.genci.fr/llms.txt
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: GENCI (Grand équipement national de calcul intensif) is the French national agency for high-performance computing, which funds and coordinates France's national supercomputing infrastructure and allocates computing hours on national HPC and quantum systems to academic and industrial researchers, and represents France in European HPC initiatives. Its public site genci.fr publishes news and newsletters; its support portal support.genci.fr is a login-only service for allocated users. No public developer API, specification or developer documentation was found.
image: https://www.genci.fr//sites/default/files/brique/image/08-2023/Metatags.png
layout: provider
modified: '2026-11-24'
name: GENCI
nav: Providers
network: true
overview: 'GENCI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, High Performance Computing, Supercomputing, Research Infrastructure, and Government.


  GENCI''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 13.3
      score: 5.9
      weight: 0.15
    base: 9.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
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
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genci/genci-2026-12-08T211548.png
security:
- kind: domain-security
  name: GENCI Domain Security
  slug: genci-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: genci
tags:
- Company
- High Performance Computing
- Supercomputing
- Research Infrastructure
- Government
- France
- Quantum Computing
website: https://genci.fr/
---
