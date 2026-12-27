---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: Yodeck Agentic Access
  operation_count: 36
  slug: yodeck-signage-agentic-access
  summary_line: 36 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.yodeck.com/api/v2
  baseurl_source: declared
  description: Multi-zone screen layouts that split a display into regions.
  name: Yodeck Layouts API
  slug: yodeck-signage-layouts-api
- baseURL: https://app.yodeck.com/api/v2
  baseurl_source: declared
  description: Images, videos, documents, web pages, and app content assets.
  name: Yodeck Media API
  slug: yodeck-signage-media-api
- baseURL: https://app.yodeck.com/api/v2
  baseurl_source: declared
  description: Ordered sequences of media with per-item duration and transitions.
  name: Yodeck Playlists API
  slug: yodeck-signage-playlists-api
- baseURL: https://app.yodeck.com/api/v2
  baseurl_source: declared
  description: Time-based rules controlling what plays where and when.
  name: Yodeck Schedules API
  slug: yodeck-signage-schedules-api
- baseURL: https://app.yodeck.com/api/v2
  baseurl_source: declared
  description: Screens (monitors/players), their status, and remote control.
  name: Yodeck Screens API
  slug: yodeck-signage-screens-api
- baseURL: https://app.yodeck.com/api/v2
  baseurl_source: declared
  description: Reusable groupings of media, playlists, and layouts.
  name: Yodeck Shows API
  slug: yodeck-signage-shows-api
- baseURL: https://app.yodeck.com/api/v2
  baseurl_source: declared
  description: Separate environments with their own users, permissions, and content.
  name: Yodeck Workspaces API
  slug: yodeck-signage-workspaces-api
artifact_total: 23
collections:
- collection_type: open
  name: Yodeck REST API (Modeled) Layouts API
  slug: open-yodeck-signage-layouts-api
- collection_type: open
  name: Yodeck REST API (Modeled) Layouts Media API
  slug: open-yodeck-signage-media-api
- collection_type: open
  name: Yodeck REST API (Modeled) Layouts Playlists API
  slug: open-yodeck-signage-playlists-api
- collection_type: open
  name: Yodeck REST API (Modeled) Layouts Schedules API
  slug: open-yodeck-signage-schedules-api
- collection_type: open
  name: Yodeck REST API (Modeled) Layouts Screens API
  slug: open-yodeck-signage-screens-api
- collection_type: open
  name: Yodeck REST API (Modeled) Layouts Shows API
  slug: open-yodeck-signage-shows-api
- collection_type: open
  name: Yodeck REST API (Modeled) Layouts Workspaces API
  slug: open-yodeck-signage-workspaces-api
- collection_type: open
  name: Yodeck REST API (Modeled)
  slug: open-yodeck-signage
common:
- group: company
  title: ''
  type: Blog
  url: https://www.yodeck.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.yodeck.com/feed/
- group: other
  href: https://artifacts.apis.io/yodeck-signage/capabilities/yodeck-signage-capability-edges.yml
  title: Yodeck Business Capability Map
  type: CapabilityMap
  url: capabilities/yodeck-signage-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/yodeck-signage/agentic-access/yodeck-signage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yodeck-signage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yodeck-signage/security/yodeck-signage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yodeck-signage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/yodeck-signage/authentication/yodeck-signage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yodeck-signage-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.yodeck.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yodeck
- group: docs
  title: ''
  type: Documentation
  url: https://www.yodeck.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://app.yodeck.com/api-docs/
- group: start
  title: ''
  type: SignUp
  url: https://app.yodeck.com/signup/
- group: commercial
  href: https://artifacts.apis.io/yodeck-signage/plans/yodeck-signage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yodeck-signage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/yodeck-signage/rate-limits/yodeck-signage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yodeck-signage-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yodeck-signage/finops/yodeck-signage-finops.yml
  title: ''
  type: FinOps
  url: finops/yodeck-signage-finops.yml
created: '2026-07-05'
description: Yodeck is a cloud-based digital signage platform for managing screens and content at scale, typically on Raspberry Pi based players. It lets teams upload and organize media, build playlists and multi-zone layouts, schedule content, group shows, and monitor and control players remotely. Alongside the web app, Yodeck publishes a REST API (documented at app.yodeck.com/api-docs and available to Premium and Enterprise plans) that programmatically manages media, playlists, layouts, screens/monitors, schedules, shows, and workspaces using named, role-scoped API tokens. Players also expose a local-only Player HTTP API for on-device apps. The public REST reference is behind an account login, so the API surface documented here is modeled from Yodeck's published resource set rather than copied from live spec files.
finops:
- has_sources: true
  method: generated
  name: Yodeck Finops
  primary_unit: ''
  service_category: Digital Signage and Screen Management
  slug: yodeck-signage-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yodeck-signage.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.yodeck.com over HTTP.
  name: Yodeck MCP Server
  slug: yodeck-signage
modified: '2026-10-06'
name: Yodeck
nav: Providers
network: true
overview: 'Yodeck publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Layouts API, Media API, Playlists API, and 4 more. Tagged areas include Digital Signage, Screen Management, Content Management, Media, and Playlists.


  The Yodeck catalog on APIs.io includes 1 Spectral governance ruleset.


  Yodeck''s developer surface includes engineering blog, authentication, documentation, API reference, signup flow, and 9 more developer resources.'
plans:
- name: Yodeck Plans Pricing
  plan_count: 4
  slug: yodeck-signage-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 3
  name: Yodeck Rate Limits
  slug: yodeck-signage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Yodeck API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 2
  slug: yodeck-signage-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.45
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 52.1
    developer_ergonomics: 31.4
    discoverability: 68.3
    operational_transparency: 7.1
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/yodeck-signage/yodeck-signage-2026-09-02T171309.png
security:
- kind: authentication
  name: Yodeck Authentication
  slug: yodeck-signage-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Yodeck Domain Security
  slug: yodeck-signage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yodeck-signage
tags:
- Digital Signage
- Screen Management
- Content Management
- Media
- Playlists
- Scheduling
- Raspberry Pi
website: https://www.yodeck.com
---
