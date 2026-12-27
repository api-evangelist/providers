---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.simplyprint.io
  baseurl_source: declared
  description: SimplyPrint REST API for managing printers, print queues, files, users, filament, webhooks and more; base https://api.simplyprint.io/{companyId}/, authenticated with an X-API-KEY header or an OAuth2 B
  name: SimplyPrint API
  slug: simplyprint-io-api
artifact_total: 20
common:
- group: build
  title: ''
  type: SDKs
  url: https://simplyprint.io/libraries
- group: operate
  href: https://artifacts.apis.io/simplyprint-io/rate-limits/simplyprint-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simplyprint-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simplyprint-io/plans/simplyprint-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simplyprint-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/simplyprint-io/rules/simplyprint-io-rules.yml
  title: ''
  type: Spectral
  url: rules/simplyprint-io-rules.yml
- group: design
  href: https://artifacts.apis.io/simplyprint-io/json-ld/simplyprint-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simplyprint-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/simplyprint-io/vocabulary/simplyprint-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simplyprint-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/simplyprint-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simplyprint-io/data-model/simplyprint-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simplyprint-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/simplyprint-io/components/simplyprint-io-components.yml
  title: ''
  type: Components
  url: components/simplyprint-io-components.yml
- group: operate
  href: https://artifacts.apis.io/simplyprint-io/changelog/simplyprint-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/simplyprint-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/simplyprint-io/conventions/simplyprint-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simplyprint-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/simplyprint-io/sandbox/simplyprint-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/simplyprint-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://simplyprint.io/security
- group: auth
  href: https://artifacts.apis.io/simplyprint-io/authentication/simplyprint-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simplyprint-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/simplyprint-io/scopes/simplyprint-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/simplyprint-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/simplyprint-io/lifecycle/simplyprint-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/simplyprint-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simplyprint-io/lifecycle/simplyprint-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simplyprint-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simplyprint-io/errors/simplyprint-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simplyprint-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simplyprint-io/conformance/simplyprint-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simplyprint-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/simplyprint-io/overlays/simplyprint-io-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/simplyprint-io-mcp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/simplyprint-io/llms/simplyprint-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simplyprint-io-llms.txt
- group: build
  href: https://artifacts.apis.io/simplyprint-io/mcp/simplyprint-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/simplyprint-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/simplyprint-io/mcp/simplyprint-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/simplyprint-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/simplyprint-io/well-known/simplyprint-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simplyprint-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/simplyprint-io/hosts/simplyprint-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simplyprint-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/simplyprint-io/integrations/simplyprint-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/simplyprint-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/simplyprint-io/vendors/simplyprint-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simplyprint-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/simplyprint-io/packages/simplyprint-io-packages.yml
  title: ''
  type: Packages
  url: packages/simplyprint-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://simplyprint.io/setup-guide
- group: auth
  href: https://artifacts.apis.io/simplyprint-io/security/simplyprint-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/simplyprint-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/simplyprint-io/security/simplyprint-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplyprint-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simplyprint.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://simplyprint.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.simplyprint.io/
- group: docs
  title: ''
  type: Documentation
  url: https://simplyprint.io/features/api
- group: operate
  title: ''
  type: Support
  url: https://help.simplyprint.io/en/
- group: company
  title: ''
  type: Blog
  url: https://simplyprint.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://simplyprint.io/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://simplyprint.io/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://simplyprint.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://simplyprint.io/panel/signup
- group: start
  title: ''
  type: Login
  url: https://simplyprint.io/panel/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simplyprint.io/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simplyprint.io/legal/privacy
- group: auth
  title: ''
  type: Security
  url: https://simplyprint.io/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.simplyprint.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SimplyPrint
- group: design
  title: ''
  type: Webhooks
  url: https://simplyprint.io/features/webhooks
- group: operate
  title: ''
  type: Community
  url: https://simplyprint.io/discord
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/simplyprint/simplyprint-claude-plugin
created: '2026-11-25'
description: SimplyPrint (SimplyPrint ApS, Denmark) is a cloud 3D-printer management platform for slicing, monitoring, queueing and fleet management, used by makers, print farms, schools and enterprises. Its developer offering includes a REST API documented at apidocs.simplyprint.io, outbound webhooks for print, printer and queue events, and an MCP server for connecting AI assistants to a SimplyPrint account.
image: https://cdn.simplyprint.io/i/static/og/default.jpg
json_schemas:
- name: GetIdQueueGetpaginateditemsResponse
  property_count: 25
  slug: simplyprint-io-get-id-queue-getpaginateditems-response
- name: GetIdWebhooksGetResponse
  property_count: 4
  slug: simplyprint-io-get-id-webhooks-get-response
- name: PostIdCustomFieldsGetResponse
  property_count: 5
  slug: simplyprint-io-post-id-custom-fields-get-response
- name: PostIdPrintersGetfarmoverviewResponse
  property_count: 13
  slug: simplyprint-io-post-id-printers-getfarmoverview-response
- name: PostIdPrintersOneclickprintResponse
  property_count: 11
  slug: simplyprint-io-post-id-printers-oneclickprint-response
- name: PostIdWebhooksCreateResponse
  property_count: 4
  slug: simplyprint-io-post-id-webhooks-create-response
jsonld:
- class_count: 85
  name: Simplyprint Io Context
  property_count: 114
  slug: simplyprint-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at simplyprint.io requiring OAuth; 93 tools listed.
  name: SimplyPrint MCP
  slug: simplyprint-mcp
modified: '2026-11-25'
name: SimplyPrint
nav: Providers
network: true
overview: 'SimplyPrint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Printing, Printer Management, Fleet Management, and Manufacturing.


  The SimplyPrint catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SimplyPrint''s developer surface includes changelog, sandbox, authentication, getting-started guide, API reference, documentation, support, and 43 more developer resources.'
plans:
- name: SimplyPrint Plans Pricing
  plan_count: 8
  slug: simplyprint-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 4
  name: SimplyPrint Rate Limits
  slug: simplyprint-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: SimplyPrint API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 3
  slug: simplyprint-io-rules
scopes:
- name: SimplyPrint Scopes
  scope_count: 28
  slug: simplyprint-io-scopes
  summary_line: 28 scopes
score:
  band: strong
  composite: 64.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.63
      facet: regulatory
      mean: 15.1
      score: 39.3
      weight: 0.15
    base: 60.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.99
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 26.5
    developer_ergonomics: 71.5
    discoverability: 85.0
    operational_transparency: 90.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.0
  provenance:
    conformance: first-party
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
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SimplyPrint Authentication
  slug: simplyprint-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: SimplyPrint Domain Security
  slug: simplyprint-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SimplyPrint Trust Center
  slug: simplyprint-io-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 4
skills:
- name: simplyprint-io-approve-pending-queue-items
  slug: simplyprint-io-approve-pending-queue-items
  url: https://artifacts.apis.io/simplyprint-io/skills/simplyprint-io-approve-pending-queue-items.md
- name: simplyprint-io-control-a-printer
  slug: simplyprint-io-control-a-printer
  url: https://artifacts.apis.io/simplyprint-io/skills/simplyprint-io-control-a-printer.md
- name: simplyprint-io-manage-webhooks
  slug: simplyprint-io-manage-webhooks
  url: https://artifacts.apis.io/simplyprint-io/skills/simplyprint-io-manage-webhooks.md
- name: simplyprint-io-queue-a-print
  slug: simplyprint-io-queue-a-print
  url: https://artifacts.apis.io/simplyprint-io/skills/simplyprint-io-queue-a-print.md
slug: simplyprint-io
tags:
- Company
- 3D Printing
- Printer Management
- Fleet Management
- Manufacturing
- Cloud
- Webhook
- MCP
website: https://simplyprint.io/
---
