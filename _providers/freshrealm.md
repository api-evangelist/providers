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
- description: API documentation not publicly available
  name: FreshRealm API
  slug: freshrealm-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/freshrealm/hosts/freshrealm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freshrealm-hosts.yml
- group: other
  href: https://artifacts.apis.io/freshrealm/vendors/freshrealm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freshrealm-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://freshrealm.com/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FreshRealm
- group: auth
  href: https://artifacts.apis.io/freshrealm/security/freshrealm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freshrealm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freshrealm.com/
coverage:
  checked: '2026-12-02'
  detail: FreshRealm website provides no public API documentation or machine‑readable spec.
  evidence:
  - status: 200
    url: https://freshrealm.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: FreshRealm is a Food-as-a-Service (FaaS) company that provides fresh meal solutions to brands and retailers. It partners with companies like Marley Spoon to deliver fresh food at scale, leveraging a national infrastructure to reduce costs and accelerate market reach. FreshRealm offers omnichannel, asset‑light enablement, and supports D2C growth, nutrition programs, and specialty meal offerings such as UFC‑branded meals. The company focuses on innovative fresh food logistics, sustainability, and performance nutrition for a broad consumer base.
image: https://freshrealm.com/wp-content/uploads/2024/07/cropped-favicon.png
layout: provider
modified: '2026-12-02'
name: FreshRealm
nav: Providers
network: true
overview: FreshRealm is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Food, Services, Fresh Food, B2B, and Function-as-a-Service.
random_paper: 25
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.58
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
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 4.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freshrealm/freshrealm-2026-12-08T210839.png
security:
- kind: domain-security
  name: FreshRealm Domain Security
  slug: freshrealm-domain-security
  summary_line: TLSv1.3 · DMARC
slug: freshrealm
tags:
- Food
- Services
- Fresh Food
- B2B
- Function-as-a-Service
website: https://freshrealm.com/
---
