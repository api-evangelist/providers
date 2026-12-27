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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/kimnchai-com/mcp/kimnchai-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/kimnchai-com-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/kimnchai-com/vendors/kimnchai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kimnchai-com-vendors.yml
- group: other
  href: https://artifacts.apis.io/kimnchai-com/hosts/kimnchai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kimnchai-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kimnchai.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://mulddae.kimnchai.com/blog
- group: company
  title: ''
  type: Website
  url: https://kimnchai.com/
- group: auth
  href: https://artifacts.apis.io/kimnchai-com/security/kimnchai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kimnchai-com-domain-security.yml
- group: other
  href: https://artifacts.apis.io/kimnchai-com/privacy/kimnchai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kimnchai-com-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: All attempted OpenAPI spec URLs on kimnchai.com and its subdomains returned 404, and no documentation host was found.
  evidence:
  - status: 404
    url: https://kimnchai.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: kimnchai.com appears to be a personal Korean website that aggregates public data related to fishing tides, water temperature, and wave information, providing tools such as mulddae.kimnchai.com for tide forecasts and learnk.kimnchai.com for personal notes. The site does not present itself as a corporate entity, nor does it publish an API, developer portal, or any formal documentation. Consequently, there is insufficient evidence to confirm the existence of a company behind the domain, and no official website or API endpoints can be verified.
layout: provider
modified: '2026-10-29'
name: kimnchai-com
nav: Providers
network: true
overview: 'kimnchai-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Personal Site, Data Aggregation, Fishing, Korean, and Public Data.


  kimnchai-com''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 13.3
      score: 3.7
      weight: 0.15
    base: 7.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.41
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 48.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kimnchai-com/kimnchai-com-2026-11-03T134412.png
security:
- kind: domain-security
  name: kimnchai-com Domain Security
  slug: kimnchai-com-domain-security
  summary_line: TLSv1.3
slug: kimnchai-com
tags:
- Personal Site
- Data Aggregation
- Fishing
- Korean
- Public Data
website: https://kimnchai.com/
---
