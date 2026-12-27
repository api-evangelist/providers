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
  href: https://artifacts.apis.io/latina-dev/llms/latina-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/latina-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/latina-dev/hosts/latina-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/latina-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/latina-dev/vendors/latina-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/latina-dev-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://latina.dev/privacy
- group: other
  title: ''
  type: Leadership
  url: https://latina.dev/resources/stage/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.latina.dev/#/pages/getting-started
- group: auth
  href: https://artifacts.apis.io/latina-dev/security/latina-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latina-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://latina.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.latina.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Latina-Dev
coverage:
  checked: '2026-11-15'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known hosts.
  evidence:
  - status: 404
    url: https://api.latina.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Latina Dev is an open‑source directory and community that showcases Latina software engineers across student, individual contributor, and leadership levels. The platform aims to increase visibility, provide networking opportunities, and empower the next generation of Latina tech leaders through a searchable roster, resources, conferences, and a supportive community.
image: https://latina.dev/img/featured-image.png
layout: provider
modified: '2026-11-14'
name: Latina Dev
nav: Providers
network: true
overview: 'Latina Dev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Directory, Community, Open Source, Diversity, and Engineering.


  Latina Dev''s developer surface includes getting-started guide, documentation, and 8 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.84
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 15.1
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/latina-dev/latina-dev-2026-12-08T224003.png
security:
- kind: domain-security
  name: Latina Dev Domain Security
  slug: latina-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: latina-dev
tags:
- Directory
- Community
- Open Source
- Diversity
- Engineering
website: https://latina.dev/
---
