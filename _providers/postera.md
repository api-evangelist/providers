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
  href: https://artifacts.apis.io/postera/hosts/postera-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/postera-hosts.yml
- group: other
  href: https://artifacts.apis.io/postera/vendors/postera-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/postera-vendors.yml
- group: build
  href: https://artifacts.apis.io/postera/packages/postera-packages.yml
  title: ''
  type: SDKs
  url: packages/postera-packages.yml
- group: build
  href: https://artifacts.apis.io/postera/packages/postera-packages.yml
  title: ''
  type: Packages
  url: packages/postera-packages.yml
- group: auth
  href: https://artifacts.apis.io/postera/security/postera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postera.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postera.ai/terms-and-conditions/
- group: company
  title: ''
  type: Newsroom
  url: https://postera.ai/news
- group: other
  title: ''
  type: Leadership
  url: https://postera.ai/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/postera-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/postera-ai
- group: other
  title: ''
  type: X
  url: https://x.com/postera_ai
coverage:
  checked: '2026-12-23'
  detail: PostEra now operates as an AI-first biotech whose Proton platform is used in-house and with pharma partners; postera.ai links no docs, API or developer pages, its former Manifold hosts (api.postera.ai, manifold.postera.ai) no longer resolve in DNS, covid.postera.ai 301s to the homepage, and its only PyPI package is an empty 0.0.1 name reservation.
  evidence:
  - status: 200
    url: https://postera.ai/
  - status: 404
    url: https://postera.ai/llms.txt
  - status: 301
    url: https://covid.postera.ai/
  - status: 200
    url: https://pypi.org/pypi/postera/json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'PostEra is an AI-first biotech company that uses Proton, its machine-learning platform for medicinal chemistry, to close the design-make-test cycle and discover new medicines, both in an internal pipeline focused on women''s health and fertility and in co-discovery partnerships with pharma companies such as Pfizer. It helped launch the COVID Moonshot open-science project. PostEra does not run a public developer program: its former Manifold platform hosts no longer resolve, and its GitHub organization publishes research code rather than API clients.'
image: https://admin.postera.ai/wp-content/uploads/2022/08/image-5.jpg
layout: provider
modified: '2026-12-23'
name: PostEra
nav: Providers
network: true
overview: PostEra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, Machine Learning, and Medicinal Chemistry.
random_paper: 6
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 8.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.63
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PostEra Domain Security
  slug: postera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: postera
tags:
- Company
- Biotechnology
- Drug Discovery
- Machine Learning
- Medicinal Chemistry
- Artificial Intelligence
website: https://postera.ai/
---
