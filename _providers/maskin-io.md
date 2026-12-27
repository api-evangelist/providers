---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 243
  human_in_the_loop: 13
  name: Maskin Agentic Access
  operation_count: 372
  slug: maskin-io-agentic-access
  summary_line: 372 operations · 243 acting · 13 human-in-the-loop
api_count: 2
apis:
- description: Remote Model Context Protocol server (streamable HTTP) listed in the official MCP Registry as io.github.sindre-ai/maskin. It exposes the Maskin verbs as tools under the mcp__maskin__ namespace (object
  name: Maskin MCP Server
  slug: maskin-mcp-server
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Account API from Maskin, for account.
  name: Maskin Account API
  slug: maskin-io-account-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Actors API from Maskin, for actors.
  name: Maskin Actors API
  slug: maskin-io-actors-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Agent Skill Attachments API from Maskin, for agent skill attachments.
  name: Maskin Agent Skill Attachments API
  slug: maskin-io-agent-skill-attachments-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Agents API from Maskin, for agents.
  name: Maskin Agents API
  slug: maskin-io-agents-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Auth API from Maskin, for auth.
  name: Maskin Auth API
  slug: maskin-io-auth-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The billing API from Maskin, for billing.
  name: Maskin Billing API
  slug: maskin-io-billing-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Briefing API from Maskin, for briefing.
  name: Maskin Briefing API
  slug: maskin-io-briefing-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The claude-oauth API from Maskin, for claude-oauth.
  name: Maskin Claude OAUTH API
  slug: maskin-io-claude-oauth-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Conversations API from Maskin, for conversations.
  name: Maskin Conversations API
  slug: maskin-io-conversations-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The data API from Maskin, for data.
  name: Maskin Data API
  slug: maskin-io-data-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Desktop API from Maskin, for desktop.
  name: Maskin Desktop API
  slug: maskin-io-desktop-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Devices API from Maskin, for devices.
  name: Maskin Devices API
  slug: maskin-io-devices-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The events API from Maskin, for events.
  name: Maskin Events API
  slug: maskin-io-events-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The extensions API from Maskin, for extensions.
  name: Maskin Extensions API
  slug: maskin-io-extensions-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Feature Flags API from Maskin, for feature flags.
  name: Maskin Feature Flags API
  slug: maskin-io-feature-flags-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Files API from Maskin, for files.
  name: Maskin Files API
  slug: maskin-io-files-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The For You API from Maskin, for for you.
  name: Maskin For You API
  slug: maskin-io-for-you-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Graph API from Maskin, for graph.
  name: Maskin Graph API
  slug: maskin-io-graph-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Imports API from Maskin, for imports.
  name: Maskin Imports API
  slug: maskin-io-imports-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The installed-loops API from Maskin, for installed-loops.
  name: Maskin Installed Loops API
  slug: maskin-io-installed-loops-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The integrations API from Maskin, for integrations.
  name: Maskin Integrations API
  slug: maskin-io-integrations-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Internal API from Maskin, for internal.
  name: Maskin Internal API
  slug: maskin-io-internal-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The keychain API from Maskin, for keychain.
  name: Maskin Keychain API
  slug: maskin-io-keychain-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The loops API from Maskin, for loops.
  name: Maskin Loops API
  slug: maskin-io-loops-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Marketplace API from Maskin, for marketplace.
  name: Maskin Marketplace API
  slug: maskin-io-marketplace-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Mini-apps API from Maskin, for mini-apps.
  name: Maskin Mini Apps API
  slug: maskin-io-mini-apps-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Notification Preferences API from Maskin, for notification preferences.
  name: Maskin Notification Preferences API
  slug: maskin-io-notification-preferences-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Notifications API from Maskin, for notifications.
  name: Maskin Notifications API
  slug: maskin-io-notifications-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The oauth API from Maskin, for oauth.
  name: Maskin OAuth API
  slug: maskin-io-oauth-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Objects API from Maskin, for objects.
  name: Maskin Objects API
  slug: maskin-io-objects-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Receipt intake API from Maskin, for receipt intake.
  name: Maskin Receipt intake API
  slug: maskin-io-receipt-intake-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The relationships API from Maskin, for relationships.
  name: Maskin Relationships API
  slug: maskin-io-relationships-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Saved Views API from Maskin, for saved views.
  name: Maskin Saved Views API
  slug: maskin-io-saved-views-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Search API from Maskin, for search.
  name: Maskin Search API
  slug: maskin-io-search-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Sessions API from Maskin, for sessions.
  name: Maskin Sessions API
  slug: maskin-io-sessions-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Skills API from Maskin, for skills.
  name: Maskin Skills API
  slug: maskin-io-skills-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Subscriptions API from Maskin, for subscriptions.
  name: Maskin Subscriptions API
  slug: maskin-io-subscriptions-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Telemetry API from Maskin, for telemetry.
  name: Maskin Telemetry API
  slug: maskin-io-telemetry-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Transcriptions API from Maskin, for transcriptions.
  name: Maskin Transcriptions API
  slug: maskin-io-transcriptions-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The triggers API from Maskin, for triggers.
  name: Maskin Triggers API
  slug: maskin-io-triggers-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The User Display Settings API from Maskin, for user display settings.
  name: Maskin User Display Settings API
  slug: maskin-io-user-display-settings-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Voice API from Maskin, for voice.
  name: Maskin Voice API
  slug: maskin-io-voice-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Web Push API from Maskin, for web push.
  name: Maskin Web Push API
  slug: maskin-io-web-push-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The workspace-invitations API from Maskin, for workspace-invitations.
  name: Maskin Workspace Invitations API
  slug: maskin-io-workspace-invitations-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The Workspace Skills API from Maskin, for workspace skills.
  name: Maskin Workspace Skills API
  slug: maskin-io-workspace-skills-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The workspaces API from Maskin, for workspaces.
  name: Maskin Workspaces API
  slug: maskin-io-workspaces-api
- baseURL: https://maskin.io
  baseurl_source: declared
  description: The YouTube API from Maskin, for youtube.
  name: Maskin YouTube API
  slug: maskin-io-youtube-api
artifact_total: 64
common:
- group: agent
  href: https://artifacts.apis.io/maskin-io/agentic-access/maskin-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maskin-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/maskin-io/rate-limits/maskin-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maskin-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/maskin-io/plans/maskin-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maskin-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/maskin-io/rules/maskin-io-rules.yml
  title: ''
  type: Spectral
  url: rules/maskin-io-rules.yml
- group: design
  href: https://artifacts.apis.io/maskin-io/json-ld/maskin-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/maskin-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/maskin-io/vocabulary/maskin-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/maskin-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/maskin-io/data-model/maskin-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maskin-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/maskin-io/changelog/maskin-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/maskin-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/maskin-io/conventions/maskin-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/maskin-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/maskin-io/security/maskin-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maskin-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maskin-io/authentication/maskin-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maskin-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/maskin-io/scopes/maskin-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/maskin-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/maskin-io/lifecycle/maskin-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/maskin-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/maskin-io/errors/maskin-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/maskin-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/maskin-io/conformance/maskin-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maskin-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/maskin-io/overlays/maskin-io-maskin-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/maskin-io-maskin-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/maskin-io/llms/maskin-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maskin-io-llms.txt
- group: build
  href: https://artifacts.apis.io/maskin-io/mcp/maskin-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/maskin-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/maskin-io/mcp/maskin-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/maskin-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/maskin-io/well-known/maskin-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maskin-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/maskin-io/hosts/maskin-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/maskin-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/maskin-io/integrations/maskin-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/maskin-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/maskin-io/vendors/maskin-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/maskin-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/maskin-io/security/maskin-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maskin-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maskin.io/
- group: docs
  title: ''
  type: Documentation
  url: https://maskin.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://maskin.io/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://maskin.io/docs/quickstart/
- group: operate
  title: ''
  type: ChangeLog
  url: https://maskin.io/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sindre-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/sindre-ai/maskin
- group: start
  title: ''
  type: Login
  url: https://maskin.io/login
- group: start
  title: ''
  type: SignUp
  url: https://maskin.io/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maskin.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maskin.io/terms/
- group: operate
  title: ''
  type: Support
  url: https://maskin.io/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://maskin.io/docs/what-is-maskin/
- group: auth
  title: ''
  type: Security
  url: https://maskin.io/docs/security/
created: '2026-12-25'
description: 'Maskin is an open-source (Apache 2.0), MCP-native workspace where people and AI agents work together on one pipeline of insights, bets and tasks, from customer signal to shipped work and a measured outcome. It runs as a managed cloud workspace at maskin.io or self-hosted from the sindre-ai/maskin repository. The product is API-first: the web app, agents and MCP clients all drive one Hono HTTP API documented with OpenAPI, and a remote MCP server at https://maskin.io/mcp exposes the same verbs as tools. Maskin is operated by Mesh Firm ApS (Denmark) and built by Vaerksted.'
image: https://maskin.io/og-image-home.png
json_schemas:
- name: CreateVoiceSessionBody
  property_count: 2
  slug: maskin-io-create-voice-session-body
- name: HangupVoiceSessionBody
  property_count: 3
  slug: maskin-io-hangup-voice-session-body
- name: HangupVoiceSessionResponse
  property_count: 7
  slug: maskin-io-hangup-voice-session-response
- name: TranscribeFileResponse
  property_count: 10
  slug: maskin-io-transcribe-file-response
- name: VoiceSessionOfferBody
  property_count: 2
  slug: maskin-io-voice-session-offer-body
- name: VoiceSessionOfferResponse
  property_count: 3
  slug: maskin-io-voice-session-offer-response
jsonld:
- class_count: 13
  name: Maskin Io Context
  property_count: 43
  slug: maskin-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at maskin.io over streamable HTTP requiring an API key; 66 tools listed.
  name: Maskin MCP Server
  slug: io-github-sindre-ai-maskin
modified: '2026-12-25'
name: Maskin
nav: Providers
network: true
overview: 'Maskin publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Account API, Actors API, Agent Skill Attachments API, and 45 more. Tagged areas include Company, AI Agents, MCP, Workspace, and Product Management.


  The Maskin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Maskin''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, signup flow, support, and 31 more developer resources.'
plans:
- name: Maskin Plans Pricing
  plan_count: 6
  slug: maskin-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 8
  name: Maskin Rate Limits
  slug: maskin-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Maskin API Rules
  rule_count: 42
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 10
  slug: maskin-io-rules
scopes:
- name: Maskin Scopes
  scope_count: 1
  slug: maskin-io-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 53.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.05
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 61.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 47
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 100.0
security:
- kind: authentication
  name: Maskin Authentication
  slug: maskin-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Maskin Domain Security
  slug: maskin-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Maskin Vulnerability Disclosure
  slug: maskin-io-vulnerability-disclosure
  summary_line: contact published
slug: maskin-io
tags:
- Company
- AI Agents
- MCP
- Workspace
- Product Management
- Open Source
- Collaboration
- Automation
website: https://maskin.io/
---
