---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://pocketshare.io
  baseurl_source: declared
  description: REST API for searching rentable Android phones, renting one with a spending cap, connecting it, changing its duration or cap and ending the rental, reading billing balances, receipts and statements, s
  name: PocketShare API
  slug: pocketshare-io-api
- description: Hosted streamable-HTTP MCP server that lets AI agents search phones, rent one with a required spending cap, install an APK from an https URL, read the UI tree, tap, swipe, type, take screenshots, read
  name: PocketShare MCP Server
  slug: pocketshare-io-mcp
artifact_total: 19
common:
- group: operate
  href: https://artifacts.apis.io/pocketshare-io/rate-limits/pocketshare-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pocketshare-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pocketshare-io/plans/pocketshare-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pocketshare-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pocketshare-io/rules/pocketshare-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pocketshare-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pocketshare-io/json-ld/pocketshare-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pocketshare-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pocketshare-io/vocabulary/pocketshare-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pocketshare-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pocketshare-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pocketshare-io/data-model/pocketshare-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pocketshare-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/pocketshare-io/cli/pocketshare-io-cli.yml
  title: ''
  type: CLI
  url: cli/pocketshare-io-cli.yml
- group: design
  href: https://artifacts.apis.io/pocketshare-io/conventions/pocketshare-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pocketshare-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/pocketshare-io/conventions/pocketshare-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pocketshare-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pocketshare-io/authentication/pocketshare-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pocketshare-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pocketshare-io/scopes/pocketshare-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pocketshare-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/pocketshare-io/lifecycle/pocketshare-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pocketshare-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pocketshare-io/errors/pocketshare-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pocketshare-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pocketshare-io/conformance/pocketshare-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pocketshare-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/pocketshare-io/overlays/pocketshare-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pocketshare-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pocketshare-io/llms/pocketshare-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pocketshare-io-llms.txt
- group: build
  href: https://artifacts.apis.io/pocketshare-io/mcp/pocketshare-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pocketshare-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pocketshare-io/mcp/pocketshare-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pocketshare-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pocketshare-io/well-known/pocketshare-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pocketshare-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pocketshare-io/hosts/pocketshare-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pocketshare-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pocketshare-io/vendors/pocketshare-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pocketshare-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/pocketshare-io/packages/pocketshare-io-packages.yml
  title: ''
  type: SDKs
  url: packages/pocketshare-io-packages.yml
- group: build
  href: https://artifacts.apis.io/pocketshare-io/packages/pocketshare-io-packages.yml
  title: ''
  type: Packages
  url: packages/pocketshare-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://pocketshare.io/status
- group: auth
  href: https://artifacts.apis.io/pocketshare-io/security/pocketshare-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pocketshare-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pocketshare.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pocketshare.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://pocketshare.io/docs/reference/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://pocketshare.io/docs/get-started/
- group: company
  title: ''
  type: Blog
  url: https://pocketshare.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://pocketshare.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://pocketshare.io/app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pocketshare.io/docs/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pocketshare.io/docs/legal/privacy/
- group: operate
  title: ''
  type: Roadmap
  url: https://pocketshare.io/docs/reference/roadmap/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pocketshare.io/docs/legal/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://pocketshare.io/docs/legal/privacy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://pocketshare.io/mcp
  - status: 200
    url: https://pocketshare.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: PocketShare rents real, physical Android phones by the minute for app development and testing. Phones belong to hosts who list their spare devices; a renter can control a rented phone's live screen and install APKs in the browser, put it in adb devices with `pocketshare connect` for Android Studio, adb, scrcpy, Appium or Maestro, or drive it from the pocketshare CLI, `pocketshare run` in CI, a REST API at https://pocketshare.io/v2 and a hosted MCP server at https://pocketshare.io/mcp for AI agents. Every rental carries a spending cap, agent rentals have a daily limit and an idle timeout, and billing is prepaid credit per started minute plus relay data per GB.
image: https://pocketshare.io/social-preview.png
json_schemas:
- name: GetV2HostLogRequestsIdResponse
  property_count: 9
  slug: pocketshare-io-get-v2-host-log-requests-id-response
- name: GetV2PhonesIdResponse
  property_count: 14
  slug: pocketshare-io-get-v2-phones-id-response
- name: GetV2RentalsIdResponse
  property_count: 31
  slug: pocketshare-io-get-v2-rentals-id-response
- name: GetV2RenterRentalsIdResponse
  property_count: 31
  slug: pocketshare-io-get-v2-renter-rentals-id-response
- name: PostV2HostHubsIdLogsResponse
  property_count: 9
  slug: pocketshare-io-post-v2-host-hubs-id-logs-response
- name: PutV2RentalsIdSpendingCapResponse
  property_count: 31
  slug: pocketshare-io-put-v2-rentals-id-spending-cap-response
jsonld:
- class_count: 48
  name: Pocketshare Io Context
  property_count: 84
  slug: pocketshare-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at pocketshare.io over streamable HTTP requiring OAuth; 17 tools listed.
  name: PocketShare MCP server
  slug: pocketshare-mcp-server
modified: '2026-12-25'
name: PocketShare
nav: Providers
network: true
overview: 'PocketShare is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Android, Device Cloud, Mobile Testing, and Real Devices.


  The PocketShare catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PocketShare''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: PocketShare Plans Pricing
  plan_count: 1
  slug: pocketshare-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: PocketShare Rate Limits
  slug: pocketshare-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: PocketShare API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: pocketshare-io-rules
scopes:
- name: PocketShare Scopes
  scope_count: 7
  slug: pocketshare-io-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    base: 45.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.45
  coverage:
    artifact_dirs: 27
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 38.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PocketShare Authentication
  slug: pocketshare-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: PocketShare Domain Security
  slug: pocketshare-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: pocketshare-io-manage-agent-spend
  slug: pocketshare-io-manage-agent-spend
  url: https://artifacts.apis.io/pocketshare-io/skills/pocketshare-io-manage-agent-spend.md
- name: pocketshare-io-rent-and-test-a-phone
  slug: pocketshare-io-rent-and-test-a-phone
  url: https://artifacts.apis.io/pocketshare-io/skills/pocketshare-io-rent-and-test-a-phone.md
- name: pocketshare-io-review-billing
  slug: pocketshare-io-review-billing
  url: https://artifacts.apis.io/pocketshare-io/skills/pocketshare-io-review-billing.md
slug: pocketshare-io
tags:
- Company
- Android
- Device Cloud
- Mobile Testing
- Real Devices
- MCP
- AI Agents
- CLI
- Developer Tools
website: https://pocketshare.io/
---
