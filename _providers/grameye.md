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
api_count: 1
apis:
- description: Developer API for GramEye platform, providing access to test results and device data.
  name: GramEye API
  slug: grameye-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/grameye/hosts/grameye-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grameye-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grameye.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://grameye.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/grameye
- group: auth
  href: https://artifacts.apis.io/grameye/security/grameye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grameye-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grameye.com
coverage:
  checked: '2026-12-03'
  detail: The provider's site returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://grameye.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: GramEye Inc. develops AI‑driven automated Gram‑staining and microbial testing equipment for healthcare facilities. Founded in 2020 in Osaka, Japan, the company aims to improve antibiotic stewardship by providing rapid, accurate bacterial identification. Their platform combines hardware, cloud analytics, and a developer API that lets labs integrate test results into electronic health records and research pipelines. GramEye serves hospitals, clinical labs, and research institutions worldwide, emphasizing data privacy, regulatory compliance, and open integration.
image: https://storage.googleapis.com/production-os-assets/assets/534a7aa0-3146-4cd7-bc18-e5eb58f2d7a8
layout: provider
modified: '2026-12-02'
name: GramEye Inc.
nav: Providers
network: true
overview: GramEye Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Artificial Intelligence, Microbiology, Diagnostics, and Japan.
random_paper: 26
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 12.1
      score: 3.7
      weight: 0.15
    base: 8.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.95
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grameye/grameye-2026-12-08T213110.png
security:
- kind: domain-security
  name: GramEye Inc. Domain Security
  slug: grameye-domain-security
  summary_line: TLSv1.3
slug: grameye
tags:
- Healthcare
- Artificial Intelligence
- Microbiology
- Diagnostics
- Japan
website: https://grameye.com
---
