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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 4
  name: SocialClaw Agentic Access
  operation_count: 91
  slug: getsocialclaw-com-agentic-access
  summary_line: 91 operations · 47 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://getsocialclaw.com
  baseurl_source: declared
  description: Read and refresh post, account, and run analytics.
  name: SocialClaw Analytics API
  slug: getsocialclaw-com-analytics-api
- baseURL: https://getsocialclaw.com
  baseurl_source: declared
  description: Upload, register, delete, and deliver SocialClaw-managed media.
  name: SocialClaw Assets and Media Delivery API
  slug: getsocialclaw-com-assets-and-media-delivery-api
- baseURL: https://getsocialclaw.com
  baseurl_source: declared
  description: Routes called by identity providers, billing systems, app stores, and Meta webhooks.
  name: SocialClaw Auth, Billing, and Provider Callbacks API
  slug: getsocialclaw-com-auth-billing-and-provider-callbacks-api
- baseURL: https://getsocialclaw.com
  baseurl_source: declared
  description: Same-origin routes used by the SocialClaw sign-in, sign-up, verification, and password recovery pages.
  name: SocialClaw Browser Authentication API
  slug: getsocialclaw-com-browser-authentication-api
- baseURL: https://getsocialclaw.com
  baseurl_source: declared
  description: Start OAuth or manual connections, inspect connected accounts, capabilities, settings, and provider discovery actions.
  name: SocialClaw Connections and Accounts API
  slug: getsocialclaw-com-connections-and-accounts-api
- baseURL: https://getsocialclaw.com
  baseurl_source: declared
  description: Cookie-authenticated routes used by the SocialClaw dashboard. These are documented for completeness, but API-key clients should use the public /v1 routes above.
  name: SocialClaw Dashboard Browser API
  slug: getsocialclaw-com-dashboard-browser-api-api
- baseURL: https://getsocialclaw.com
  baseurl_source: declared
  description: Validate schedule payloads, preview campaign graphs, create runs, publish drafts, and manage post lifecycle.
  name: SocialClaw Publishing Runs and Posts API
  slug: getsocialclaw-com-publishing-runs-and-posts-api
- baseURL: https://getsocialclaw.com
  baseurl_source: declared
  description: Health checks, API key validation, and workspace key management.
  name: SocialClaw Status and Authentication API
  slug: getsocialclaw-com-status-and-authentication-api
artifact_total: 41
common:
- group: other
  href: https://artifacts.apis.io/getsocialclaw-com/capabilities/getsocialclaw-com-capability-edges.yml
  title: SocialClaw Business Capability Map
  type: CapabilityMap
  url: capabilities/getsocialclaw-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getsocialclaw-com/agentic-access/getsocialclaw-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getsocialclaw-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getsocialclaw-com/plans/getsocialclaw-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getsocialclaw-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getsocialclaw-com/rules/getsocialclaw-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getsocialclaw-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getsocialclaw-com/json-ld/getsocialclaw-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getsocialclaw-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getsocialclaw-com/vocabulary/getsocialclaw-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getsocialclaw-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getsocialclaw-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getsocialclaw-com/data-model/getsocialclaw-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getsocialclaw-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/getsocialclaw-com/cli/getsocialclaw-com-cli.yml
  title: ''
  type: CLI
  url: cli/getsocialclaw-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/getsocialclaw-com/changelog/getsocialclaw-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getsocialclaw-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/getsocialclaw-com/conventions/getsocialclaw-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getsocialclaw-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/getsocialclaw-com/conventions/getsocialclaw-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getsocialclaw-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getsocialclaw-com/authentication/getsocialclaw-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getsocialclaw-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/getsocialclaw-com/errors/getsocialclaw-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getsocialclaw-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getsocialclaw-com/conformance/getsocialclaw-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getsocialclaw-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getsocialclaw-com/llms/getsocialclaw-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getsocialclaw-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getsocialclaw-com/mcp/getsocialclaw-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getsocialclaw-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getsocialclaw-com/well-known/getsocialclaw-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getsocialclaw-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getsocialclaw-com/hosts/getsocialclaw-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getsocialclaw-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getsocialclaw.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://getsocialclaw.com/sign-up?next=%2Fdashboard
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getsocialclaw.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://getsocialclaw.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://getsocialclaw.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/getsocialclaw-com/security/getsocialclaw-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsocialclaw-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsocialclaw.com/
- group: docs
  title: ''
  type: Documentation
  url: https://getsocialclaw.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://getsocialclaw.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://getsocialclaw.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://getsocialclaw.com/blog
created: '2026-11-10'
description: SocialClaw provides a social media scheduling platform tailored for AI agents, enabling automated posting across multiple networks. It offers AI-driven content generation, video creation, and workflow automation, supporting integrations with tools like Claude, ChatGPT, and Codex. Users can manage accounts, assets, and approvals in a unified workspace, schedule posts, and analyze reach and engagement. The service includes a marketplace for user‑generated content and a suite of free tools for caption generation and optimal posting times.
image: https://getsocialclaw.com/ui/blog/alternatives-shared/post-to-all-socials.jpg
json_schemas:
- name: AnalyticsResponse
  property_count: 7
  slug: getsocialclaw-com-analytics-response
- name: AppleNativeAuthRequest
  property_count: 6
  slug: getsocialclaw-com-apple-native-auth-request
- name: AssetImportRequest
  property_count: 2
  slug: getsocialclaw-com-asset-import-request
- name: AssetRegistrationRequest
  property_count: 7
  slug: getsocialclaw-com-asset-registration-request
- name: AssetResponse
  property_count: 2
  slug: getsocialclaw-com-asset-response
- name: AssetUploadRequest
  property_count: 9
  slug: getsocialclaw-com-asset-upload-request
- name: AssetsResponse
  property_count: 5
  slug: getsocialclaw-com-assets-response
- name: ConnectionStartRequest
  property_count: 6
  slug: getsocialclaw-com-connection-start-request
- name: DashboardComposeRequest
  property_count: 10
  slug: getsocialclaw-com-dashboard-compose-request
- name: DashboardSessionResponse
  property_count: 5
  slug: getsocialclaw-com-dashboard-session-response
- name: EmailAuthConfigResponse
  property_count: 3
  slug: getsocialclaw-com-email-auth-config-response
- name: HealthResponse
  property_count: 7
  slug: getsocialclaw-com-health-response
- name: JobsResponse
  property_count: 3
  slug: getsocialclaw-com-jobs-response
- name: KeyCreateRequest
  property_count: 2
  slug: getsocialclaw-com-key-create-request
- name: KeyCreateResponse
  property_count: 4
  slug: getsocialclaw-com-key-create-response
- name: KeyValidationResponse
  property_count: 3
  slug: getsocialclaw-com-key-validation-response
- name: KeysResponse
  property_count: 2
  slug: getsocialclaw-com-keys-response
- name: OkResponse
  property_count: 1
  slug: getsocialclaw-com-ok-response
- name: ScheduleEnvelope
  property_count: 6
  slug: getsocialclaw-com-schedule-envelope
- name: ValidateResponse
  property_count: 10
  slug: getsocialclaw-com-validate-response
- name: WebhookResponse
  property_count: 1
  slug: getsocialclaw-com-webhook-response
jsonld:
- class_count: 71
  name: Getsocialclaw Com Context
  property_count: 159
  slug: getsocialclaw-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at getsocialclaw.com requiring an API key.
  name: SocialClaw MCP Server
  slug: getsocialclaw-com-mcp-yml
modified: '2026-11-10'
name: SocialClaw
nav: Providers
network: true
overview: 'SocialClaw publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Analytics API, Assets and Media Delivery API, Auth, Billing, and Provider Callbacks API, and 5 more. Tagged areas include Company, Social Media, AI Agents, Automation, and Scheduling.


  The SocialClaw catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SocialClaw''s developer surface includes CLI, changelog, authentication, signup flow, getting-started guide, documentation, API reference, and 23 more developer resources.'
plans:
- name: SocialClaw Plans Pricing
  plan_count: 3
  slug: getsocialclaw-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: SocialClaw API Rules
  rule_count: 65
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 9
  slug: getsocialclaw-com-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.47
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.2
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getsocialclaw-com/getsocialclaw-com-2026-12-08T212215.png
security:
- kind: authentication
  name: SocialClaw Authentication
  slug: getsocialclaw-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SocialClaw Domain Security
  slug: getsocialclaw-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 5
skills:
- name: getsocialclaw-com-browser-authentication
  slug: getsocialclaw-com-browser-authentication
  url: https://artifacts.apis.io/getsocialclaw-com/skills/getsocialclaw-com-browser-authentication.md
- name: getsocialclaw-com-create-and-publish-run
  slug: getsocialclaw-com-create-and-publish-run
  url: https://artifacts.apis.io/getsocialclaw-com/skills/getsocialclaw-com-create-and-publish-run.md
- name: getsocialclaw-com-mobile-auth-flow
  slug: getsocialclaw-com-mobile-auth-flow
  url: https://artifacts.apis.io/getsocialclaw-com/skills/getsocialclaw-com-mobile-auth-flow.md
- name: getsocialclaw-com-start-connection
  slug: getsocialclaw-com-start-connection
  url: https://artifacts.apis.io/getsocialclaw-com/skills/getsocialclaw-com-start-connection.md
- name: getsocialclaw-com-start-dashboard-connection
  slug: getsocialclaw-com-start-dashboard-connection
  url: https://artifacts.apis.io/getsocialclaw-com/skills/getsocialclaw-com-start-dashboard-connection.md
slug: getsocialclaw-com
tags:
- Company
- Social Media
- AI Agents
- Automation
- Scheduling
website: https://getsocialclaw.com/
---
