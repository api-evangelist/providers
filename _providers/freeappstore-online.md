---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.freeappstore.online
  baseurl_source: declared
  description: 'FreeAppStore API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: FreeAppStore API
  slug: freeappstore-online-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/freeappstore-online/plans/freeappstore-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freeappstore-online-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/freeappstore-online/rules/freeappstore-online-rules.yml
  title: ''
  type: Spectral
  url: rules/freeappstore-online-rules.yml
- group: design
  href: https://artifacts.apis.io/freeappstore-online/json-ld/freeappstore-online-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freeappstore-online-context.jsonld
- group: design
  href: https://artifacts.apis.io/freeappstore-online/vocabulary/freeappstore-online-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freeappstore-online-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/freeappstore-online/data-model/freeappstore-online-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freeappstore-online-data-model.yml
- group: auth
  href: https://artifacts.apis.io/freeappstore-online/authentication/freeappstore-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freeappstore-online-authentication.yml
- group: design
  href: https://artifacts.apis.io/freeappstore-online/conformance/freeappstore-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freeappstore-online-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freeappstore-online/llms/freeappstore-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freeappstore-online-llms.txt
- group: agent
  href: https://artifacts.apis.io/freeappstore-online/mcp/freeappstore-online-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freeappstore-online-mcp.yml
- group: agent
  href: https://artifacts.apis.io/freeappstore-online/well-known/freeappstore-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freeappstore-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/freeappstore-online/hosts/freeappstore-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freeappstore-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/freeappstore-online/vendors/freeappstore-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freeappstore-online-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freeappstore.online/terms
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@freeappstore/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freeappstore.online/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/freeappstore-online
- group: auth
  href: https://artifacts.apis.io/freeappstore-online/security/freeappstore-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freeappstore-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freeappstore.online/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.freeappstore.online/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.freeappstore.online/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.freeappstore.online/getting-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://freeappstore.online/pricing
created: '2026-11-08'
description: FreeAppStore rebuilds everyday web apps to be free of downloads, ads, trials, and subscriptions. By offering web‑based versions of popular apps, they aim to reduce costs for users and developers alike. The platform hosts a catalog of free web applications, emphasizing privacy and simplicity.
image: https://freeappstore.online/og-image.png
json_schemas:
- name: DeleteV1AppsAppidPushSubscriptionsResponse
  property_count: 2
  slug: freeappstore-online-delete-v1-apps-appid-push-subscriptions-response
- name: GetV1AuditAppsResponse
  property_count: 2
  slug: freeappstore-online-get-v1-audit-apps-response
- name: GetV1PushVapidPublicKeyResponse
  property_count: 2
  slug: freeappstore-online-get-v1-push-vapid-public-key-response
- name: PostV1UnpublishResponse
  property_count: 1
  slug: freeappstore-online-post-v1-unpublish-response
- name: PutV1AppsAppidPushSchedulesReminderidRequest
  property_count: 1
  slug: freeappstore-online-put-v1-apps-appid-push-schedules-reminderid-request
- name: PutV1AppsAppidPushSchedulesReminderidResponse
  property_count: 5
  slug: freeappstore-online-put-v1-apps-appid-push-schedules-reminderid-response
jsonld:
- class_count: 10
  name: Freeappstore Online Context
  property_count: 6
  slug: freeappstore-online-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.freeappstore.online.
  name: FreeAppStore MCP Server
  slug: freeappstore-online-mcp-yml
modified: '2026-11-08'
name: FreeAppStore
nav: Providers
network: true
overview: 'FreeAppStore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Web App, Free, No Ads, Productivity, and Finance.


  The FreeAppStore catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FreeAppStore''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 17 more developer resources.'
plans:
- name: FreeAppStore Plans Pricing
  plan_count: 1
  slug: freeappstore-online-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: FreeAppStore API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: freeappstore-online-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 13.2
      score: 17.7
      weight: 0.15
    base: 35.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.93
  coverage:
    artifact_dirs: 21
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 35.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freeappstore-online/freeappstore-online-2026-12-08T210732.png
security:
- kind: authentication
  name: FreeAppStore Authentication
  slug: freeappstore-online-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FreeAppStore Domain Security
  slug: freeappstore-online-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freeappstore-online
tags:
- Web App
- Free
- No Ads
- Productivity
- Finance
- Health and Fitness
- Learning
- Utilities
website: https://freeappstore.online/
---
