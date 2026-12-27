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
- group: agent
  href: https://artifacts.apis.io/harmonie-mutuelle/llms/harmonie-mutuelle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harmonie-mutuelle-llms.txt
- group: other
  href: https://artifacts.apis.io/harmonie-mutuelle/hosts/harmonie-mutuelle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/harmonie-mutuelle-hosts.yml
- group: other
  href: https://artifacts.apis.io/harmonie-mutuelle/vendors/harmonie-mutuelle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/harmonie-mutuelle-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.harmonie-mutuelle.fr/particuliers/informer-comprendre/avis-experts/epargne/guides
- group: auth
  href: https://artifacts.apis.io/harmonie-mutuelle/security/harmonie-mutuelle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harmonie-mutuelle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://harmonie-mutuelle.fr/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.harmonie-mutuelle.fr/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.harmonie-mutuelle.fr/politique-de-donnees
- group: operate
  title: ''
  type: Support
  url: https://www.harmonie-mutuelle.fr/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.harmonie-mutuelle.fr/faq
coverage:
  checked: '2026-11-24'
  detail: Harmonie Mutuelle publishes an llms.txt site index of insurance product pages but no API, developer portal or machine-readable contract; api.harmonie-mutuelle.fr and /developpeurs return 404.
  evidence:
  - status: 404
    url: https://api.harmonie-mutuelle.fr/
  - status: 404
    url: https://www.harmonie-mutuelle.fr/developpeurs
  - status: 200
    url: https://www.harmonie-mutuelle.fr/llms.txt
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Harmonie Mutuelle is France's largest health mutual insurer (mutuelle sante) and a member of Groupe VYV. A mission-driven mutualist company, it offers complementary health insurance, provident (prevoyance), savings and retirement solutions to individuals, self-employed workers, businesses and public-sector agents. It publishes an llms.txt site index but no public developer program or API.
layout: provider
modified: '2026-11-24'
name: Harmonie Mutuelle
nav: Providers
network: true
overview: 'Harmonie Mutuelle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Health Insurance, Mutual Insurance, and France.


  Harmonie Mutuelle''s developer surface includes documentation, support, and 8 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.89
      facet: regulatory
      mean: 16.6
      score: 10.7
      weight: 0.15
    base: 11.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.5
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
    developer_ergonomics: 14.0
    discoverability: 51.8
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
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harmonie-mutuelle/harmonie-mutuelle-2026-12-08T213931.png
security:
- kind: domain-security
  name: Harmonie Mutuelle Domain Security
  slug: harmonie-mutuelle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: harmonie-mutuelle
tags:
- Company
- Insurance
- Health Insurance
- Mutual Insurance
- France
- Retirement
- Savings
website: https://harmonie-mutuelle.fr/
---
