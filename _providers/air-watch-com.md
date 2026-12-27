---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Air Watch Com Webhooks
  slug: air-watch-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/air-watch-com/plans/air-watch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/air-watch-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/air-watch-com/asyncapi/air-watch-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/air-watch-com-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/air-watch-com/changelog/air-watch-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/air-watch-com-changelog.yml
- group: other
  href: https://artifacts.apis.io/air-watch-com/hosts/air-watch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/air-watch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/air-watch-com/vendors/air-watch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/air-watch-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.omnissa.com/trust-center/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.omnissa.com/products/workspace-one-unified-endpoint-management/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.omnissa.com/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://www.omnissa.com/newsroom/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.omnissa.com/
- group: auth
  href: https://artifacts.apis.io/air-watch-com/security/air-watch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/air-watch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.air-watch.com/
coverage:
  checked: '2026-12-07'
  detail: Documentation site returns HTML shells requiring JavaScript, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://docs.omnissa.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-06'
description: AirWatch, now part of the Omnissa brand, provides Workspace ONE UEM, a cloud‑native unified endpoint management platform. It enables IT teams to manage desktops, mobile, rugged, servers and specialty devices across Windows, macOS, iOS, Android, Linux and ChromeOS from a single console. The solution supports device onboarding, configuration, updates, security policies and application lifecycle management for organizations.
image: https://static.omnissa.com/sites/default/files/2024-09/Omnissa_Solution_Unified-Endpoint-Management_Wide_Thumbnail_Image_No-O-Treatment_552x353_2x.jpg
layout: provider
modified: '2026-12-06'
name: AirWatch
nav: Providers
network: true
overview: 'AirWatch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Unified Endpoint Management, Digital Employee Experience, Security, Virtual Desktops, and Cloud-Native.


  The AirWatch catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  AirWatch''s developer surface includes changelog, pricing, engineering blog, documentation, and 8 more developer resources.'
plans:
- name: AirWatch Plans Pricing
  plan_count: 6
  slug: air-watch-com-plans-pricing
random_paper: 20
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 27.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.52
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 21.4
  previous_composite: 26.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/air-watch-com/air-watch-com-2026-12-08T092322.png
security:
- kind: domain-security
  name: AirWatch Domain Security
  slug: air-watch-com-domain-security
  summary_line: TLSv1.3
slug: air-watch-com
tags:
- Unified Endpoint Management
- Digital Employee Experience
- Security
- Virtual Desktops
- Cloud-Native
- IT Automation
website: http://www.air-watch.com/
---
