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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 9.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/data-pulse-my/mcp/data-pulse-my-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/data-pulse-my-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/data-pulse-my/llms/data-pulse-my-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/data-pulse-my-llms.txt
- group: other
  href: https://artifacts.apis.io/data-pulse-my/hosts/data-pulse-my-hosts.yml
  title: ''
  type: Hosts
  url: hosts/data-pulse-my-hosts.yml
- group: other
  href: https://artifacts.apis.io/data-pulse-my/vendors/data-pulse-my-vendors.yml
  title: ''
  type: Vendors
  url: vendors/data-pulse-my-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.data-pulse.my/privacy.html
- group: auth
  href: https://artifacts.apis.io/data-pulse-my/security/data-pulse-my-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/data-pulse-my-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.data-pulse.my/
- group: docs
  title: ''
  type: Documentation
  url: https://www.data-pulse.my/datapulse-intro
- group: docs
  title: ''
  type: APIReference
  url: https://www.data-pulse.my/mcp-reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/r3dz4r/datapulse-my
- group: other
  href: https://artifacts.apis.io/data-pulse-my/privacy/data-pulse-my-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/data-pulse-my-privacy-policy.yml
coverage:
  checked: '2026-10-30'
  detail: API host https://api.data-pulse.my returns HTTP 502 and no OpenAPI/Swagger spec was found.
  evidence:
  - status: 502
    url: https://api.data-pulse.my/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: DataPulse provides a comprehensive dataset register for Malaysian public data sources, offering health reports, observations, and detailed metadata for over 440 datasets across sectors such as healthcare, transportation, and finance. The platform aggregates official publisher data, ensures verifiable evidence, and presents it via a searchable interface, supporting developers and analysts in accessing up-to-date public datasets.
layout: provider
modified: '2026-10-30'
name: data-pulse-my
nav: Providers
network: true
overview: 'data-pulse-my is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Public, Malaysia, and Datasets.


  data-pulse-my''s developer surface includes documentation, API reference, and 9 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/data-pulse-my/data-pulse-my-2026-11-03T130129.png
security:
- kind: domain-security
  name: data-pulse-my Domain Security
  slug: data-pulse-my-domain-security
  summary_line: TLSv1.3 · HSTS
slug: data-pulse-my
tags:
- Company
- Data
- Public
- Malaysia
- Datasets
website: https://www.data-pulse.my/
---
