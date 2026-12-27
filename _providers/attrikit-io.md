---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 2
  name: AttriKit Agentic Access
  operation_count: 41
  slug: attrikit-io-agentic-access
  summary_line: 41 operations · 18 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'The wire contract the AttriKit iOS, Android and web SDKs speak on one shared host routed by the pk_ publishable key: first-open, identify, event batches, consent, privacy deletion and the install attr'
  name: AttriKit Ingest API
  slug: attrikit-ingest-api
- description: A stdio Model Context Protocol server, @attrkit/mcp on npm, that wraps the Management API as tools for Claude Code, Codex, Cursor, Gemini CLI and other MCP clients, authenticated with an ATTRKIT_API_K
  name: AttriKit MCP Server
  slug: attrikit-mcp-server
- baseURL: https://attrikit.io
  baseurl_source: declared
  description: Create, list, and revoke delegated management keys.
  name: AttriKit API keys API
  slug: attrikit-io-api-keys-api
- baseURL: https://attrikit.io
  baseurl_source: declared
  description: Create and manage apps and app credentials.
  name: AttriKit Apps API
  slug: attrikit-io-apps-api
- baseURL: https://attrikit.io
  baseurl_source: declared
  description: Record and read campaign decisions.
  name: AttriKit Decisions API
  slug: attrikit-io-decisions-api
- baseURL: https://attrikit.io
  baseurl_source: declared
  description: Public contract discovery.
  name: AttriKit Discovery API
  slug: attrikit-io-discovery-api
- baseURL: https://attrikit.io
  baseurl_source: declared
  description: Export workspace data.
  name: AttriKit Exports API
  slug: attrikit-io-exports-api
- baseURL: https://attrikit.io
  baseurl_source: declared
  description: Inspect the current key and scope.
  name: AttriKit Identity API
  slug: attrikit-io-identity-api
- baseURL: https://attrikit.io
  baseurl_source: declared
  description: Manage ad-network connections.
  name: AttriKit Integrations API
  slug: attrikit-io-integrations-api
- baseURL: https://attrikit.io
  baseurl_source: declared
  description: Create and manage attribution links.
  name: AttriKit Links API
  slug: attrikit-io-links-api
- baseURL: https://attrikit.io
  baseurl_source: declared
  description: Read events and attribution reports.
  name: AttriKit Reporting API
  slug: attrikit-io-reporting-api
- baseURL: https://attrikit.io
  baseurl_source: declared
  description: Report events from your own backend, keyed by your own user id.
  name: AttriKit Server events API
  slug: attrikit-io-server-events-api
- baseURL: https://attrikit.io
  baseurl_source: declared
  description: Read and import spend and cost data.
  name: AttriKit Spend API
  slug: attrikit-io-spend-api
- baseURL: https://attrikit.io
  baseurl_source: declared
  description: Manage event subscriptions.
  name: AttriKit Webhooks API
  slug: attrikit-io-webhooks-api
- baseURL: https://attrikit.io
  baseurl_source: declared
  description: Manage workspace-level operational settings.
  name: AttriKit Workspace API
  slug: attrikit-io-workspace-api
artifact_total: 36
asyncapis:
- description: ''
  name: Attrikit Io Webhooks
  slug: attrikit-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/attrikit-io/asyncapi/attrikit-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/attrikit-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/attrikit-io/agentic-access/attrikit-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/attrikit-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/attrikit-io/rate-limits/attrikit-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/attrikit-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/attrikit-io/plans/attrikit-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/attrikit-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/attrikit-io/rules/attrikit-io-rules.yml
  title: ''
  type: Spectral
  url: rules/attrikit-io-rules.yml
- group: design
  href: https://artifacts.apis.io/attrikit-io/json-ld/attrikit-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/attrikit-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/attrikit-io/vocabulary/attrikit-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/attrikit-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/attrikit-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/attrikit-io/data-model/attrikit-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/attrikit-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/attrikit-io/changelog/attrikit-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/attrikit-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/attrikit-io/conventions/attrikit-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/attrikit-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/attrikit-io/conventions/attrikit-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/attrikit-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/attrikit-io/security/attrikit-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/attrikit-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/attrikit-io/lifecycle/attrikit-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/attrikit-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/attrikit-io/errors/attrikit-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/attrikit-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/attrikit-io/conformance/attrikit-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/attrikit-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/attrikit-io/llms/attrikit-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/attrikit-io-llms.txt
- group: build
  href: https://artifacts.apis.io/attrikit-io/mcp/attrikit-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/attrikit-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/attrikit-io/mcp/attrikit-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/attrikit-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/attrikit-io/well-known/attrikit-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/attrikit-io-security.txt
- group: agent
  href: https://artifacts.apis.io/attrikit-io/well-known/attrikit-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/attrikit-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/attrikit-io/hosts/attrikit-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/attrikit-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/attrikit-io/integrations/attrikit-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/attrikit-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/attrikit-io/vendors/attrikit-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/attrikit-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/attrikit-io/packages/attrikit-io-packages.yml
  title: ''
  type: SDKs
  url: packages/attrikit-io-packages.yml
- group: build
  href: https://artifacts.apis.io/attrikit-io/packages/attrikit-io-packages.yml
  title: ''
  type: Packages
  url: packages/attrikit-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/attrikit-io/authentication/attrikit-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/attrikit-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/attrikit-io/security/attrikit-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/attrikit-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/attrikit-io/security/attrikit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/attrikit-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://attrikit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://attrikit.io/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://attrikit.io/en/docs/management-api
- group: start
  title: ''
  type: GettingStarted
  url: https://attrikit.io/en/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://attrikit.io/en/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://attrikit.io/en/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KamyarTaher
- group: start
  title: ''
  type: Login
  url: https://attrikit.io/en/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://attrikit.io/en/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://attrikit.io/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://attrikit.io/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://attrikit.io/en/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://attrikit.io/en/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://attrikit.io/en/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://attrikit.io/en/docs/operating#cancel
- group: other
  title: ''
  type: DataResidency
  url: https://attrikit.io/en/privacy
created: '2026-12-24'
description: AttriKit is web-to-app install attribution for iOS and Android apps that buy ads, built by Clashware Sarl in Lausanne, Switzerland (not related to attrikit.com). Campaign links record each click and the iOS and Android SDKs report the first open; every install is labelled verified, matched, estimated or organic, and each campaign gets a scale, cut or hold decision from return after costs. Conversions go back to Meta and TikTok, revenue arrives from RevenueCat or App Store Server Notifications, and the workspace is driven through a Management API (OpenAPI 3.1), an Ingest API used by the SDKs, an Export API, signed outbound webhooks and a stdio MCP server published on npm as @attrkit/mcp.
image: https://attrikit.io/og-card.png
json_schemas:
- name: AdReportEnvelope
  property_count: 5
  slug: attrikit-io-ad-report-envelope
- name: CampaignReportEnvelope
  property_count: 2
  slug: attrikit-io-campaign-report-envelope
- name: EventDeliveriesEnvelope
  property_count: 2
  slug: attrikit-io-event-deliveries-envelope
- name: ExportRecordV2
  property_count: 44
  slug: attrikit-io-export-record-v2
- name: OverviewReportEnvelope
  property_count: 1
  slug: attrikit-io-overview-report-envelope
- name: SpendRequest
  property_count: 0
  slug: attrikit-io-spend-request
jsonld:
- class_count: 30
  name: Attrikit Io Context
  property_count: 113
  slug: attrikit-io-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 43 tools listed.
  name: AttriKit MCP server
  slug: attrkit-mcp
modified: '2026-12-24'
name: AttriKit
nav: Providers
network: true
overview: 'AttriKit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including API keys API, Apps API, Decisions API, and 12 more. Tagged areas include Company, Mobile Attribution, Marketing Analytics, Advertising, and iOS.


  The AttriKit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AttriKit''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, and 38 more developer resources.'
plans:
- name: AttriKit Plans Pricing
  plan_count: 1
  slug: attrikit-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 7
  name: AttriKit Rate Limits
  slug: attrikit-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: AttriKit API Rules
  rule_count: 73
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 13
  slug: attrikit-io-rules
score:
  band: strong
  composite: 63.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.77
      facet: regulatory
      mean: 15.1
      score: 46.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.87
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 79.5
    developer_ergonomics: 50.6
    discoverability: 81.7
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AttriKit Authentication
  slug: attrikit-io-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: AttriKit Domain Security
  slug: attrikit-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AttriKit Vulnerability Disclosure
  slug: attrikit-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: import-spend
  slug: attrikit-io-import-spend
  url: https://artifacts.apis.io/attrikit-io/skills/attrikit-io-import-spend.md
- name: launch-campaign-link
  slug: attrikit-io-launch-campaign-link
  url: https://artifacts.apis.io/attrikit-io/skills/attrikit-io-launch-campaign-link.md
- name: lookup-customer-attribution
  slug: attrikit-io-lookup-customer-attribution
  url: https://artifacts.apis.io/attrikit-io/skills/attrikit-io-lookup-customer-attribution.md
- name: review-campaign-decisions
  slug: attrikit-io-review-campaign-decisions
  url: https://artifacts.apis.io/attrikit-io/skills/attrikit-io-review-campaign-decisions.md
- name: subscribe-webhooks
  slug: attrikit-io-subscribe-webhooks
  url: https://artifacts.apis.io/attrikit-io/skills/attrikit-io-subscribe-webhooks.md
slug: attrikit-io
tags:
- Company
- Mobile Attribution
- Marketing Analytics
- Advertising
- iOS
- Android
- MCP
- Webhook
website: https://attrikit.io/
---
