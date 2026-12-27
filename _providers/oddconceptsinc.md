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
  href: https://artifacts.apis.io/oddconceptsinc/llms/oddconceptsinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oddconceptsinc-llms.txt
- group: other
  href: https://artifacts.apis.io/oddconceptsinc/hosts/oddconceptsinc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oddconceptsinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/oddconceptsinc/vendors/oddconceptsinc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oddconceptsinc-vendors.yml
- group: build
  href: https://artifacts.apis.io/oddconceptsinc/packages/oddconceptsinc-packages.yml
  title: ''
  type: SDKs
  url: packages/oddconceptsinc-packages.yml
- group: build
  href: https://artifacts.apis.io/oddconceptsinc/packages/oddconceptsinc-packages.yml
  title: ''
  type: Packages
  url: packages/oddconceptsinc-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oddconcepts.kr/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://oddconcepts.kr/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oddconcepts
- group: auth
  href: https://artifacts.apis.io/oddconceptsinc/security/oddconceptsinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oddconceptsinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oddconcepts.kr
coverage:
  checked: '2026-12-17'
  detail: No public API documentation or machine‑readable contract was found on the provider’s site.
  evidence:
  - status: 522
    url: https://api.oddconcepts.kr/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Oddconcepts is a Korean technology company offering AI-driven services for automotive accident analysis, repair estimate review, product content creation, and product search/recommendation. They also design custom AI solutions tailored to corporate workflows and decision criteria, enabling businesses to leverage advanced machine learning for operational efficiency and insight generation across automotive and e‑commerce domains.
image: https://oddconcepts.kr/images/share/company.jpg
layout: provider
modified: '2026-12-17'
name: Oddconcepts
nav: Providers
network: true
overview: Oddconcepts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automotive, E-Commerce, and Korean.
random_paper: 8
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 9.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oddconcepts Domain Security
  slug: oddconceptsinc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oddconceptsinc
tags:
- Company
- Artificial Intelligence
- Automotive
- E-Commerce
- Korean
website: https://oddconcepts.kr
---
