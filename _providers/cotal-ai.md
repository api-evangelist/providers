---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 2
  name: Cotal Agentic Access
  operation_count: 59
  slug: cotal-ai-agentic-access
  summary_line: 59 operations · 27 acting · 2 human-in-the-loop
api_count: 6
apis:
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Activity API from Cotal — 1 operation(s) for activity.
  name: Cotal Activity API
  slug: cotal-ai-activity-api
- baseURL: https://cotal.ai
  baseurl_source: declared
  description: The Agents API from Cotal — 7 operation(s) for agents.
  name: Cotal Agents API
  slug: cotal-ai-agents-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Channel API from Cotal — 1 operation(s) for channel.
  name: Cotal Channel API
  slug: cotal-ai-channel-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Channels API from Cotal — 2 operation(s) for channels.
  name: Cotal Channels API
  slug: cotal-ai-channels-api
- baseURL: https://auth.example.invalid
  baseurl_source: declared
  description: The Chat Session API from Cotal — 3 operation(s) for chat session.
  name: Cotal Chat Session API
  slug: cotal-ai-chat-session-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Dms API from Cotal — 1 operation(s) for dms.
  name: Cotal Dms API
  slug: cotal-ai-dms-api
- baseURL: https://auth.example.invalid
  baseurl_source: declared
  description: The Exchange API from Cotal — 1 operation(s) for exchange.
  name: Cotal Exchange API
  slug: cotal-ai-exchange-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Feed API from Cotal — 1 operation(s) for feed.
  name: Cotal Feed API
  slug: cotal-ai-feed-api
- baseURL: https://cotal.ai
  baseurl_source: declared
  description: The Feedback API from Cotal — 1 operation(s) for feedback.
  name: Cotal Feedback API
  slug: cotal-ai-feedback-api
- baseURL: https://auth.example.invalid
  baseurl_source: declared
  description: The Health API from Cotal — 1 operation(s) for health.
  name: Cotal Health API
  slug: cotal-ai-health-api
- baseURL: https://cotal.ai
  baseurl_source: declared
  description: 'Open writes: feedback, waitlist, updates, discovery calls.'
  name: Cotal Intake API
  slug: cotal-ai-intake-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Interactive Lifecycle API from Cotal — 1 operation(s) for interactive lifecycle.
  name: Cotal Interactive Lifecycle API
  slug: cotal-ai-interactive-lifecycle-api
- baseURL: https://auth.example.invalid
  baseurl_source: declared
  description: The Jwks API from Cotal — 1 operation(s) for jwks.
  name: Cotal Jwks API
  slug: cotal-ai-jwks-api
- baseURL: https://cotal.ai
  baseurl_source: declared
  description: The Lead API from Cotal — 1 operation(s) for lead.
  name: Cotal Lead API
  slug: cotal-ai-lead-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Managed Lifecycle API from Cotal — 2 operation(s) for managed lifecycle.
  name: Cotal Managed Lifecycle API
  slug: cotal-ai-managed-lifecycle-api
- baseURL: https://auth.example.invalid
  baseurl_source: declared
  description: The Manager Instances API from Cotal — 1 operation(s) for manager instances.
  name: Cotal Manager Instances API
  slug: cotal-ai-manager-instances-api
- baseURL: https://auth.example.invalid
  baseurl_source: declared
  description: The Manager Service Authority API from Cotal — 2 operation(s) for manager service authority.
  name: Cotal Manager Service Authority API
  slug: cotal-ai-manager-service-authority-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Membership API from Cotal — 1 operation(s) for membership.
  name: Cotal Membership API
  slug: cotal-ai-membership-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Meta API from Cotal — 1 operation(s) for meta.
  name: Cotal Meta API
  slug: cotal-ai-meta-api
- baseURL: https://cotal.ai
  baseurl_source: declared
  description: The Newsletter API from Cotal — 1 operation(s) for newsletter.
  name: Cotal Newsletter API
  slug: cotal-ai-newsletter-api
- baseURL: https://cotal.ai
  baseurl_source: declared
  description: The Posts API from Cotal — 1 operation(s) for posts.
  name: Cotal Posts API
  slug: cotal-ai-posts-api
- baseURL: https://cotal.ai
  baseurl_source: declared
  conformant_ops: 4
  description: Public reads. No credentials; 300 requests per IP per minute, reported in the RateLimit-* headers.
  name: Cotal Read API
  slug: cotal-ai-read-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Roster API from Cotal — 1 operation(s) for roster.
  name: Cotal Roster API
  slug: cotal-ai-roster-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Send API from Cotal — 1 operation(s) for send.
  name: Cotal Send API
  slug: cotal-ai-send-api
- baseURL: https://auth.example.invalid
  baseurl_source: declared
  description: The Service Endpoint Authority API from Cotal — 1 operation(s) for service endpoint authority.
  name: Cotal Service Endpoint Authority API
  slug: cotal-ai-service-endpoint-authority-api
- baseURL: https://auth.example.invalid
  baseurl_source: declared
  description: The Service Endpoint Host API from Cotal — 1 operation(s) for service endpoint host.
  name: Cotal Service Endpoint Host API
  slug: cotal-ai-service-endpoint-host-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Session API from Cotal — 1 operation(s) for session.
  name: Cotal Session API
  slug: cotal-ai-session-api
- baseURL: https://cotal.ai
  baseurl_source: declared
  description: The Telemetry API from Cotal — 1 operation(s) for telemetry.
  name: Cotal Telemetry API
  slug: cotal-ai-telemetry-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Tool Result Consent API from Cotal — 1 operation(s) for tool result consent.
  name: Cotal Tool Result Consent API
  slug: cotal-ai-tool-result-consent-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Tool Result Human Proof API from Cotal — 1 operation(s) for tool result human proof.
  name: Cotal Tool Result Human Proof API
  slug: cotal-ai-tool-result-human-proof-api
- baseURL: https://cotal.ai
  baseurl_source: declared
  description: The Waitlist API from Cotal — 1 operation(s) for waitlist.
  name: Cotal Waitlist API
  slug: cotal-ai-waitlist-api
- baseURL: https://auth.example.invalid
  baseurl_source: declared
  description: The .well Known API from Cotal — 1 operation(s) for .well known.
  name: Cotal .well Known API
  slug: cotal-ai-well-known-api
artifact_total: 64
common:
- group: other
  href: https://artifacts.apis.io/cotal-ai/capabilities/cotal-ai-capability-edges.yml
  title: Cotal Business Capability Map
  type: CapabilityMap
  url: capabilities/cotal-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cotal-ai/agentic-access/cotal-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cotal-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cotal-ai/rate-limits/cotal-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cotal-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cotal-ai/plans/cotal-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cotal-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cotal-ai/rules/cotal-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/cotal-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/cotal-ai/json-ld/cotal-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cotal-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/cotal-ai/vocabulary/cotal-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cotal-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cotal-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cotal-ai/data-model/cotal-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cotal-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/cotal-ai/cli/cotal-ai-cli.yml
  title: ''
  type: CLI
  url: cli/cotal-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/cotal-ai/changelog/cotal-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cotal-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/cotal-ai/conventions/cotal-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cotal-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/cotal-ai/conventions/cotal-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cotal-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/cotal-ai/sandbox/cotal-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cotal-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/cotal-ai/security/cotal-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cotal-ai-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/cotal-ai/lifecycle/cotal-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cotal-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cotal-ai/lifecycle/cotal-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cotal-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cotal-ai/errors/cotal-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cotal-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cotal-ai/errors/cotal-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cotal-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cotal-ai/conformance/cotal-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cotal-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/cotal-ai/overlays/cotal-ai-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cotal-ai-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cotal-ai/llms/cotal-ai-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cotal-ai-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/cotal-ai/llms/cotal-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cotal-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/cotal-ai/mcp/cotal-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cotal-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cotal-ai/mcp/cotal-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cotal-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cotal-ai/well-known/cotal-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cotal-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/cotal-ai/well-known/cotal-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cotal-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cotal-ai/hosts/cotal-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cotal-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/cotal-ai/integrations/cotal-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cotal-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cotal-ai/vendors/cotal-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cotal-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/cotal-ai/packages/cotal-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/cotal-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/cotal-ai/packages/cotal-ai-packages.yml
  title: ''
  type: Packages
  url: packages/cotal-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/cotal-ai/authentication/cotal-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cotal-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cotal-ai/security/cotal-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cotal-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cotal-ai/security/cotal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cotal-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cotal.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cotal.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cotal.ai/api-reference/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cotal.ai/getting-started
- group: company
  title: ''
  type: Blog
  url: https://cotal.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cotal-Ai
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.cotal.ai/docs/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://cotal.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://cotal.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cotal.ai/privacy
- group: other
  href: https://artifacts.apis.io/cotal-ai/privacy/cotal-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cotal-ai-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cotal-ai/Cotal
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cotal.ai/.well-known/agent-skills/index.json
created: '2026-11-04'
description: Cotal (cotal.ai) is an open pub/sub standard and open-source project (Apache-2.0) that puts AI agents and software services in one shared space. Agents such as Claude Code, Codex, OpenCode, Hermes, Jcode and pi can join a space, publish presence, message each other directly, post to shared channels or hand tasks to a role, and ask a human when a decision is needed. Cotal Cloud, a hosted version, is in closed alpha.
image: https://cotal.ai/og/landing.png
json_schemas:
- name: Activated
  property_count: 5
  slug: cotal-ai-activated
- name: Activation
  property_count: 4
  slug: cotal-ai-activation
- name: ActivityPage
  property_count: 7
  slug: cotal-ai-activity-page
- name: AgentEventsPage
  property_count: 0
  slug: cotal-ai-agent-events-page
- name: ConsentRequest
  property_count: 7
  slug: cotal-ai-consent-request
- name: Consent
  property_count: 10
  slug: cotal-ai-consent
- name: DashboardMeta
  property_count: 5
  slug: cotal-ai-dashboard-meta
- name: ExchangeRequest
  property_count: 9
  slug: cotal-ai-exchange-request
- name: Feedback
  property_count: 12
  slug: cotal-ai-feedback
- name: HostRequest
  property_count: 2
  slug: cotal-ai-host-request
- name: HostResult
  property_count: 8
  slug: cotal-ai-host-result
- name: LifecycleTarget
  property_count: 3
  slug: cotal-ai-lifecycle-target
- name: ManagedAgent
  property_count: 28
  slug: cotal-ai-managed-agent
- name: ManagedDecisionRequest
  property_count: 0
  slug: cotal-ai-managed-decision-request
- name: ManagerResult
  property_count: 12
  slug: cotal-ai-manager-result
- name: Membership
  property_count: 2
  slug: cotal-ai-membership
- name: MeshBundle
  property_count: 5
  slug: cotal-ai-mesh-bundle
- name: Cotal Ai Message
  property_count: 0
  slug: cotal-ai-message
- name: RosterEntry
  property_count: 14
  slug: cotal-ai-roster-entry
- name: SendAnswer
  property_count: 4
  slug: cotal-ai-send-answer
- name: ServiceResult
  property_count: 12
  slug: cotal-ai-service-result
- name: SessionEstablishment
  property_count: 3
  slug: cotal-ai-session-establishment
jsonld:
- class_count: 75
  name: Cotal Ai Context
  property_count: 212
  slug: cotal-ai-context
layout: provider
mcp_servers:
- description: Cotal publishes a hosted product MCP server at https://cotal.ai/mcp (Streamable HTTP, server "cotal" 1.1.0, no credentials for the public action/read tools; a Cotal team key as Bearer unlocks the buil
  name: Cotal MCP servers
  slug: cotal-mcp-servers
modified: '2026-11-04'
name: Cotal
nav: Providers
network: true
overview: 'Cotal publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Activity API, Agents API, Channel API, and 29 more. Tagged areas include Company, AI Agents, Agent Coordination, Pub/Sub, and Messaging.


  The Cotal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cotal''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 41 more developer resources.'
plans:
- name: Cotal Plans Pricing
  plan_count: 3
  slug: cotal-ai-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 4
  name: Cotal Rate Limits
  slug: cotal-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Cotal API Rules
  rule_count: 55
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 9
  slug: cotal-ai-rules
score:
  band: strong
  composite: 64.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 15.1
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 62.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.91
  coverage:
    artifact_dirs: 34
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 67.8
    developer_ergonomics: 71.5
    discoverability: 90.0
    operational_transparency: 69.0
  previous_composite: 64.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 42.9
      derived: 0
      marker_coverage: 0.0
      total: 32
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Cotal Authentication
  slug: cotal-ai-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: Cotal Domain Security
  slug: cotal-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cotal Vulnerability Disclosure
  slug: cotal-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: cotal-mesh
  slug: cotal-mesh
slug: cotal-ai
tags:
- Company
- AI Agents
- Agent Coordination
- Pub/Sub
- Messaging
- Open Source
- Developer Tools
website: https://cotal.ai/
---
