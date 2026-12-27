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
- description: Provides access to Earth Force platform data and operations as described in the portal documentation.
  name: Earth Force API
  slug: earth-force-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/earth-force-technologies/hosts/earth-force-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/earth-force-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/earth-force-technologies/vendors/earth-force-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/earth-force-technologies-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/earthforce
- group: auth
  href: https://artifacts.apis.io/earth-force-technologies/security/earth-force-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earth-force-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.earthforce.io/
created: '2026-10-24'
description: Earth Force Technologies provides precision fuel treatment solutions for forest management, leveraging real-time sensor data and mapping to reduce wildfire risk and promote healthy forests at landscape scale. Their platform offers operators guided treatment planning, field data collection via tablets, and transparent project administration through a web portal, supporting large‑scale restoration and climate resilience initiatives.
image: http://static1.squarespace.com/static/66a3b980f103795cdd7482c8/t/66bb8555978c1f77b318f98f/1723565397568/Earth+Force+%281%29.png?format=1500w
layout: provider
modified: '2026-10-24'
name: Earth Force Technologies
nav: Providers
network: true
overview: Earth Force Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Forestry, Environmental, Technology, and Wildfire Prevention.
random_paper: 33
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 4.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/earth-force-technologies/earth-force-technologies-2026-11-03T131213.png
security:
- kind: domain-security
  name: Earth Force Technologies Domain Security
  slug: earth-force-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: earth-force-technologies
tags:
- Company
- Forestry
- Environmental
- Technology
- Wildfire Prevention
website: https://www.earthforce.io/
---
