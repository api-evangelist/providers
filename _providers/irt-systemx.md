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
- group: docs
  title: ''
  type: Documentation
  url: https://www.irt-systemx.fr/documentation/sur-le-blog-contribuer-a-levaluation-des-performances-environnementales-des-entreprises-avec-les-jumeaux-numeriques-simulables/
- group: other
  href: https://artifacts.apis.io/irt-systemx/hosts/irt-systemx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/irt-systemx-hosts.yml
- group: build
  href: https://artifacts.apis.io/irt-systemx/packages/irt-systemx-packages.yml
  title: ''
  type: SDKs
  url: packages/irt-systemx-packages.yml
- group: build
  href: https://artifacts.apis.io/irt-systemx/packages/irt-systemx-packages.yml
  title: ''
  type: Packages
  url: packages/irt-systemx-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.irt-systemx.fr/news/lirt-systemx-partage-son-plan-daction-en-faveur-de-legalite-entre-les-femmes-et-les-hommes-pour-2022-et-affiche-son-index-degalite-professionnelle/
- group: auth
  href: https://artifacts.apis.io/irt-systemx/security/irt-systemx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/irt-systemx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://irt-systemx.fr/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IRT-SystemX
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.irt-systemx.fr/mentions-legales-et-credits/
coverage:
  checked: '2026-11-24'
  detail: irt-systemx.fr is a WordPress institutional site with no API docs, llms.txt or published contract (only the stock WordPress /wp-json/ index); its developer output is open-source research libraries on GitHub and PyPI.
  evidence:
  - status: 200
    url: https://www.irt-systemx.fr/
  - status: 404
    url: https://www.irt-systemx.fr/llms.txt
  - status: 200
    url: https://github.com/IRT-SystemX
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: 'IRT SystemX (Institut de Recherche Technologique SystemX) is a French technological research institute, based in Paris-Saclay, working on digital engineering of complex systems: AI, digital twins, cybersecurity, mobility and energy. It runs no public developer API program; its machine-facing output is open-source research software in the IRT-SystemX GitHub organization and Python libraries on PyPI (lips-benchmark, uqmodels, dqm-ml, tadkit-core).'
layout: provider
modified: '2026-11-24'
name: IRT SystemX
nav: Providers
network: true
overview: 'IRT SystemX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research, Artificial Intelligence, Digital Twin, and Open Source.


  IRT SystemX''s developer surface includes documentation and 8 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 10.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 46.4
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
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/irt-systemx/irt-systemx-2026-12-08T221323.png
security:
- kind: domain-security
  name: IRT SystemX Domain Security
  slug: irt-systemx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: irt-systemx
tags:
- Company
- Research
- Artificial Intelligence
- Digital Twin
- Open Source
- France
website: https://irt-systemx.fr/
---
