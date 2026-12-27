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
  title: Facebook
  type: ParentCompany
  url: https://apis.io/providers/facebook/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bloomsburyai/cape-webservices/issues
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/bloomsburyai/cape-webservices/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/bloomsbury/security/bloomsbury-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomsbury-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bloomsbury/well-known/bloomsbury-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomsbury-well-known.yml
- group: build
  href: https://artifacts.apis.io/bloomsbury/packages/bloomsbury-packages.yml
  title: ''
  type: Packages
  url: packages/bloomsbury-packages.yml
- group: build
  href: https://artifacts.apis.io/bloomsbury/packages/bloomsbury-packages.yml
  title: ''
  type: SDKs
  url: packages/bloomsbury-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bloomsburyai
- group: build
  title: Cape (open source)
  type: SourceCode
  url: https://github.com/bloomsburyai/cape-webservices
- group: company
  title: ''
  type: Website
  url: http://bloomsbury.ai
- group: commercial
  href: https://artifacts.apis.io/bloomsbury/terms/bloomsbury-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomsbury-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/bloomsbury/data-license/bloomsbury-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomsbury-data-license.yml
created: '2026-07-17'
description: Bloomsbury AI was a London-based natural-language-processing startup, backed by Seedcamp, that built Cape — an API making it easy to build software that answers questions about the contents of documents (machine reading / document question answering). Bloomsbury AI was acquired by Facebook in 2018; the hosted Cape API is terminated and bloomsbury.ai now serves only a farewell page. The team open sourced the Cape stack (web services, document QA, machine reader, and clients) under the bloomsburyai GitHub organization, which remains publicly available as archival source. This API Evangelist profile preserves that identity and the open-source footprint.
image: https://avatars.githubusercontent.com/u/35221555
layout: provider
modified: '2026-07-18'
name: Bloomsbury
nav: Providers
network: true
overview: Bloomsbury is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Natural Language Processing, and Question Answering.
random_paper: 22
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    - against: base
      contribution: -0.81
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 8.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  open_source:
    applies: true
    score: 0.0
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomsbury/bloomsbury-2026-07-25T203411.png
security:
- kind: domain-security
  name: Bloomsbury Domain Security
  slug: bloomsbury-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bloomsbury
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Natural Language Processing
- Question Answering
- Machine Reading
- Document Processing
- Open Source
- Acquired
website: http://bloomsbury.ai
---
