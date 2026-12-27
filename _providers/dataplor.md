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
- description: Location data API providing place, brand, and foot traffic information.
  name: Dataplor API
  slug: dataplor-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/dataplor/llms/dataplor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dataplor-llms.txt
- group: other
  href: https://artifacts.apis.io/dataplor/hosts/dataplor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dataplor-hosts.yml
- group: other
  href: https://artifacts.apis.io/dataplor/vendors/dataplor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dataplor-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dataplor.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.dataplor.com/resources/press/
- group: company
  title: ''
  type: Blog
  url: https://www.dataplor.com/resources/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dataPlor
- group: auth
  href: https://artifacts.apis.io/dataplor/security/dataplor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dataplor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dataplor.com/
coverage:
  checked: '2026-11-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on api.dataplor.com despite probing common spec paths.
  evidence:
  - status: 404
    url: https://api.dataplor.com/openapi.json
  - status: 404
    url: https://api.dataplor.com/openapi.yaml
  - status: 404
    url: https://api.dataplor.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Dataplor builds the world’s most trusted source of place, brand, and foot traffic data, powering decisions for major companies on where to build, sell, and invest. They deliver near‑real‑time global location intelligence with proprietary AI, machine learning, and human validation, ensuring accurate, up‑to‑date place data at scale.
image: https://www.dataplor.com/wp-content/uploads/2026/11/Dataplor_Share_Image.png
layout: provider
modified: '2026-11-30'
name: Dataplor
nav: Providers
network: true
overview: 'Dataplor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Location Data, Artificial Intelligence, GIS, and Real-Time.


  Dataplor''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 9.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.95
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Dataplor Domain Security
  slug: dataplor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dataplor
tags:
- Company
- Location Data
- Artificial Intelligence
- GIS
- Real-Time
website: https://www.dataplor.com/
---
