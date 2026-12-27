---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 75.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 107
  human_in_the_loop: 3
  name: Notra Agentic Access
  operation_count: 204
  slug: usenotra-com-agentic-access
  summary_line: 204 operations · 107 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.usenotra.com
  baseurl_source: declared
  description: The Agent API from Notra, for agent.
  name: Notra Agent API
  slug: usenotra-com-agent-api
- baseURL: https://api.usenotra.com
  baseurl_source: declared
  description: Inspect Autopilot for a workspace, or start and stop runs as a workspace owner or admin.
  name: Notra Autopilot API
  slug: usenotra-com-autopilot-api
- baseURL: https://api.usenotra.com
  baseurl_source: declared
  description: The Autopilot outreach API from Notra, for autopilot outreach.
  name: Notra Autopilot outreach API
  slug: usenotra-com-autopilot-outreach-api
- baseURL: https://api.usenotra.com
  baseurl_source: declared
  description: Manage chat sessions. Organization is inferred from the API key (identity.externalId).
  name: Notra Chats API
  slug: usenotra-com-chats-api
- baseURL: https://api.usenotra.com
  baseurl_source: declared
  description: Manage posts, brand identities, and GitHub or Linear integrations, and queue content generation. Organization is inferred from the API key (identity.externalId).
  name: Notra Content API
  slug: usenotra-com-content-api
- baseURL: https://api.usenotra.com
  baseurl_source: declared
  description: Public API status, keyless pricing quotes and authenticated workspace discovery.
  name: Notra Discovery API
  slug: usenotra-com-discovery-api
- baseURL: https://api.usenotra.com
  baseurl_source: declared
  description: Manage event-based content generation triggered by GitHub webhooks. Organization is inferred from the API key (identity.externalId).
  name: Notra Event Triggers API
  slug: usenotra-com-event-triggers-api
- baseURL: https://api.usenotra.com
  baseurl_source: declared
  description: Collect and triage feedback submitted by AI agents. Agents post to the organization's feedback URL without credentials; reading and triage require an API key with feedback.read or feedback.write.
  name: Notra Feedback API
  slug: usenotra-com-feedback-api
- baseURL: https://api.usenotra.com
  baseurl_source: declared
  description: 'Manage generative engine optimization: projects, tracking settings, prompts, prompt sequences, competitors, scans, visibility reads, content gaps and briefs, agent readiness and AI traffic. GET and DE'
  name: Notra GEO API
  slug: usenotra-com-geo-api
- baseURL: https://api.usenotra.com
  baseurl_source: declared
  description: Manage scheduled content generation. Organization is inferred from the API key (identity.externalId).
  name: Notra Schedules API
  slug: usenotra-com-schedules-api
- baseURL: https://api.usenotra.com
  baseurl_source: declared
  description: Notra Sites are hosted blogs and changelogs built from a GitHub repository. Read Sites and their deployments, start builds, preview posts on a Site, open pull requests that publish posts to it, and ma
  name: Notra Sites API
  slug: usenotra-com-sites-api
- baseURL: https://api.usenotra.com
  baseurl_source: declared
  description: Manage reusable writing skills. Organization is inferred from the API key (identity.externalId).
  name: Notra Skills API
  slug: usenotra-com-skills-api
- baseURL: https://api.usenotra.com
  baseurl_source: declared
  description: Manage outbound webhook subscriptions and delivery history.
  name: Notra Webhooks API
  slug: usenotra-com-webhooks-api
artifact_total: 35
asyncapis:
- description: ''
  name: Usenotra Com Webhooks
  slug: usenotra-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/usenotra-com/capabilities/usenotra-com-capability-edges.yml
  title: Notra Business Capability Map
  type: CapabilityMap
  url: capabilities/usenotra-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/usenotra-com/agentic-access/usenotra-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usenotra-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/usenotra-com/rate-limits/usenotra-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usenotra-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usenotra-com/plans/usenotra-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usenotra-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usenotra-com/rules/usenotra-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usenotra-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usenotra-com/json-ld/usenotra-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usenotra-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/usenotra-com/vocabulary/usenotra-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usenotra-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usenotra-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usenotra-com/asyncapi/usenotra-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/usenotra-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/usenotra-com/data-model/usenotra-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usenotra-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/usenotra-com/conventions/usenotra-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/usenotra-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/usenotra-com/conventions/usenotra-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/usenotra-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/usenotra-com/security/usenotra-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/usenotra-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usenotra-com/authentication/usenotra-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usenotra-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/usenotra-com/errors/usenotra-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usenotra-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usenotra-com/conformance/usenotra-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usenotra-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usenotra-com/llms/usenotra-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usenotra-com-llms.txt
- group: other
  href: https://artifacts.apis.io/usenotra-com/a2a/usenotra-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/usenotra-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/usenotra-com/mcp/usenotra-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usenotra-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/usenotra-com/well-known/usenotra-com-usenotra-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usenotra-com-usenotra-security.txt
- group: auth
  href: https://artifacts.apis.io/usenotra-com/well-known/usenotra-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usenotra-com-security.txt
- group: agent
  href: https://artifacts.apis.io/usenotra-com/well-known/usenotra-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usenotra-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usenotra-com/hosts/usenotra-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usenotra-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usenotra-com/vendors/usenotra-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usenotra-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usenotra.com/terms
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@usenotra/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usenotra.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.usenotra.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usenotra
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.usenotra.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.usenotra.com/blog/author/jan
- group: start
  title: ''
  type: GettingStarted
  url: https://www.usenotra.com/showcase/cal-com/onboarding-v3-and-fraud-controls
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usenotra.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.usenotra.com
- group: docs
  title: ''
  type: APIReference
  url: https://www.usenotra.com/docs/api-reference/sites/get-a-site
- group: auth
  href: https://artifacts.apis.io/usenotra-com/security/usenotra-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/usenotra-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/usenotra-com/security/usenotra-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usenotra-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usenotra-com/security/usenotra-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usenotra-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usenotra.com/
created: '2026-11-27'
description: Notra (formerly Usenotra) provides AI‑driven visibility tools that monitor how large language models like ChatGPT, Claude and Gemini mention your brand. The platform offers features such as autopilot scanning, persona analysis, conversation replay, site traffic insights, and free scans to help businesses improve AI search presence. Users can start for free, explore demos, and upgrade via tiered pricing plans. Notra aims to give actionable recommendations to boost AI‑engine recommendations and track competitor mentions across the web.
image: https://www.usenotra.com/og-image.png
json_schemas:
- name: GeoAgentReadinessResponse
  property_count: 6
  slug: usenotra-com-geo-agent-readiness-response
- name: GeoContentGapsResponse
  property_count: 6
  slug: usenotra-com-geo-content-gaps-response
- name: GeoMcpAnalyticsResponse
  property_count: 13
  slug: usenotra-com-geo-mcp-analytics-response
- name: GeoSentimentResponse
  property_count: 6
  slug: usenotra-com-geo-sentiment-response
- name: GeoShelfListResponse
  property_count: 3
  slug: usenotra-com-geo-shelf-list-response
- name: GeoWebAnalyticsBreakdownsResponse
  property_count: 12
  slug: usenotra-com-geo-web-analytics-breakdowns-response
jsonld:
- class_count: 120
  name: Usenotra Com Context
  property_count: 279
  slug: usenotra-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.usenotra.com.
  name: Notra MCP Server
  slug: usenotra-com-mcp-yml
modified: '2026-11-27'
name: Notra
nav: Providers
network: true
overview: 'Notra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Agent API, Autopilot API, Autopilot outreach API, and 10 more. Tagged areas include Artificial Intelligence, Visibility, Marketing, Analytics, and Software-as-a-Service.


  The Notra catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Notra''s developer surface includes authentication, pricing, changelog, engineering blog, getting-started guide, documentation, API reference, and 32 more developer resources.'
plans:
- name: Notra Plans Pricing
  plan_count: 9
  slug: usenotra-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 18
  name: Notra Rate Limits
  slug: usenotra-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Notra API Rules
  rule_count: 63
  severity_counts:
    error: 48
    hint: 0
    info: 5
    warn: 10
  slug: usenotra-com-rules
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.57
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 76.1
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Notra Authentication
  slug: usenotra-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Notra Domain Security
  slug: usenotra-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Notra Vulnerability Disclosure
  slug: usenotra-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Notra Trust Center
  slug: usenotra-com-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: usenotra-com-create-and-run-schedule
  slug: usenotra-com-create-and-run-schedule
  url: https://artifacts.apis.io/usenotra-com/skills/usenotra-com-create-and-run-schedule.md
- name: usenotra-com-manage-event-trigger
  slug: usenotra-com-manage-event-trigger
  url: https://artifacts.apis.io/usenotra-com/skills/usenotra-com-manage-event-trigger.md
- name: usenotra-com-manage-webhooks
  slug: usenotra-com-manage-webhooks
  url: https://artifacts.apis.io/usenotra-com/skills/usenotra-com-manage-webhooks.md
- name: usenotra-com-send-outreach-pitch
  slug: usenotra-com-send-outreach-pitch
  url: https://artifacts.apis.io/usenotra-com/skills/usenotra-com-send-outreach-pitch.md
- name: usenotra-com-start-autopilot-run
  slug: usenotra-com-start-autopilot-run
  url: https://artifacts.apis.io/usenotra-com/skills/usenotra-com-start-autopilot-run.md
slug: usenotra-com
tags:
- Artificial Intelligence
- Visibility
- Marketing
- Analytics
- Software-as-a-Service
website: https://usenotra.com/
---
