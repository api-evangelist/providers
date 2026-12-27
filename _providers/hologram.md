---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Hologram Agentic Access
  operation_count: 23
  slug: hologram-agentic-access
  summary_line: 23 operations · 13 acting
api_count: 1
apis:
- baseURL: https://dashboard.hologram.io/api/1
  baseurl_source: declared
  description: The Cellular Links API from Hologram — 6 operation(s) for cellular links.
  name: Hologram Cellular Links API
  slug: hologram-cellular-links-api
- baseURL: https://dashboard.hologram.io/api/1
  baseurl_source: declared
  description: The Devices API from Hologram — 3 operation(s) for devices.
  name: Hologram Devices API
  slug: hologram-devices-api
- baseURL: https://dashboard.hologram.io/api/1
  baseurl_source: declared
  description: The Messaging API from Hologram — 1 operation(s) for messaging.
  name: Hologram Messaging API
  slug: hologram-messaging-api
- baseURL: https://dashboard.hologram.io/api/1
  baseurl_source: declared
  description: The Plans API from Hologram — 2 operation(s) for plans.
  name: Hologram Plans API
  slug: hologram-plans-api
- baseURL: https://dashboard.hologram.io/api/1
  baseurl_source: declared
  description: The SMS API from Hologram — 1 operation(s) for sms.
  name: Hologram SMS API
  slug: hologram-sms-api
- baseURL: https://dashboard.hologram.io/api/1
  baseurl_source: declared
  description: The Tags API from Hologram — 4 operation(s) for tags.
  name: Hologram Tags API
  slug: hologram-tags-api
- baseURL: https://dashboard.hologram.io/api/1
  baseurl_source: declared
  description: The Usage API from Hologram — 3 operation(s) for usage.
  name: Hologram Usage API
  slug: hologram-usage-api
- baseURL: https://dashboard.hologram.io/api/1
  baseurl_source: declared
  description: The Webhooks API from Hologram — 1 operation(s) for webhooks.
  name: Hologram Webhooks API
  slug: hologram-webhooks-api
artifact_total: 25
collections:
- collection_type: open
  name: Hologram REST Cellular Links API
  slug: open-hologram-cellular-links-api
- collection_type: open
  name: Hologram REST Cellular Links Devices API
  slug: open-hologram-devices-api
- collection_type: open
  name: Hologram REST Cellular Links Messaging API
  slug: open-hologram-messaging-api
- collection_type: open
  name: Hologram REST Cellular Links Plans API
  slug: open-hologram-plans-api
- collection_type: open
  name: Hologram REST Cellular Links SMS API
  slug: open-hologram-sms-api
- collection_type: open
  name: Hologram REST Cellular Links Tags API
  slug: open-hologram-tags-api
- collection_type: open
  name: Hologram REST Cellular Links Usage API
  slug: open-hologram-usage-api
- collection_type: open
  name: Hologram REST Cellular Links Webhooks API
  slug: open-hologram-webhooks-api
- collection_type: open
  name: Hologram REST API
  slug: open-hologram
common:
- group: company
  title: ''
  type: Blog
  url: https://www.hologram.io/stories/
- group: other
  href: https://artifacts.apis.io/hologram/capabilities/hologram-capability-edges.yml
  title: Hologram Business Capability Map
  type: CapabilityMap
  url: capabilities/hologram-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hologram/agentic-access/hologram-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hologram-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hologram/security/hologram-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hologram-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hologram/authentication/hologram-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hologram-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hologram-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hologramio
- group: company
  title: ''
  type: Website
  url: https://www.hologram.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hologram.io/
- group: commercial
  href: https://artifacts.apis.io/hologram/plans/hologram-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hologram-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hologram/rate-limits/hologram-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hologram-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hologram/finops/hologram-finops.yml
  title: ''
  type: FinOps
  url: finops/hologram-finops.yml
created: '2026-06-21'
description: Hologram is a global cellular IoT connectivity platform providing eUICC SIMs that roam across 550+ carrier networks in 200+ countries. The Hologram REST API lets developers activate and manage SIMs and devices, query data and SMS usage, send SMS and cloud messages to devices, manage plans and tags, and open secure Spacebridge tunnels.
finops:
- has_sources: true
  method: generated
  name: Hologram Finops
  primary_unit: ''
  service_category: IoT and Connectivity
  slug: hologram-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hologram.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.hologram.io over HTTP; 3 tools listed.
  name: Hologram MCP Server
  slug: hologram
modified: '2026-10-06'
name: Hologram
nav: Providers
network: true
overview: 'Hologram publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Cellular Links API, Devices API, Messaging API, and 5 more. Tagged areas include IoT, Cellular, Connectivity, SIM, and M2M.


  The Hologram catalog on APIs.io includes 1 Spectral governance ruleset.


  Hologram''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Hologram Plans Pricing
  plan_count: 2
  slug: hologram-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Hologram Rate Limits
  slug: hologram-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Hologram API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 2
  slug: hologram-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 20.4
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.85
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 49.3
    developer_ergonomics: 24.4
    discoverability: 68.3
    operational_transparency: 9.5
  previous_composite: 24.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hologram/hologram-2026-07-25T221329.png
security:
- kind: authentication
  name: Hologram Authentication
  slug: hologram-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hologram Domain Security
  slug: hologram-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hologram
tags:
- IoT
- Cellular
- Connectivity
- SIM
- M2M
- Machine-to-Machine
website: https://www.hologram.io/
---
