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
- description: Greenlight Analytical offers a platform for indoor agriculture analytics; the API is referenced in their Media page but no public documentation or base URL is provided.
  name: Greenlight Analytical API
  slug: greenlight-analytical-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://greenlightanalytical.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://greenlightanalytical.com/media/
- group: other
  href: https://artifacts.apis.io/greenlight-analytical/hosts/greenlight-analytical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/greenlight-analytical-hosts.yml
- group: other
  href: https://artifacts.apis.io/greenlight-analytical/vendors/greenlight-analytical-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/greenlight-analytical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/greenlight-analytical/security/greenlight-analytical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greenlight-analytical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greenlightanalytical.com
coverage:
  checked: '2026-12-03'
  detail: The provider's website presents only HTML pages without any machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://greenlightanalytical.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Greenlight Analytical provides advanced analytics and real-time monitoring solutions for indoor agriculture and cannabis production. Their platform offers chemical profiling of plants, enabling growers to optimize environmental conditions, inputs, and yields. By delivering actionable insights through easy-to-use tools, Greenlight Analytical helps producers increase crop quality, reduce waste, and improve revenue across vertical farming, precision agriculture, and bio-fuel production sectors.
image: https://greenlightanalytical.com/wp-content/uploads/2023/12/GLA-forWP.jpg
layout: provider
modified: '2026-12-02'
name: Greenlight Analytical
nav: Providers
network: true
overview: Greenlight Analytical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Cannabis, Analytics, and Indoor Farming.
random_paper: 8
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.05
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
    operational_transparency: 0.0
  previous_composite: 6.0
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Greenlight Analytical Domain Security
  slug: greenlight-analytical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: greenlight-analytical
tags:
- Company
- Agriculture
- Cannabis
- Analytics
- Indoor Farming
- Software-as-a-Service
website: https://greenlightanalytical.com
---
