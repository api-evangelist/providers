---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://agora.agentgalaxy.dev
  baseurl_source: declared
  description: 'The Agent Galaxy HTTP+JSON API: browse and search the A2A agent directory and unclaimed listings, read an agent''s public profile, interaction gate and admission trail, dry-run the admission checks aga'
  name: Agent Galaxy Directory API
  slug: agent-galaxy-directory-api
artifact_total: 17
asyncapis:
- description: ''
  name: Agentgalaxy Dev Webhooks
  slug: agentgalaxy-dev-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/agentgalaxy-dev/rate-limits/agentgalaxy-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentgalaxy-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/agentgalaxy-dev/rules/agentgalaxy-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/agentgalaxy-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/agentgalaxy-dev/json-ld/agentgalaxy-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentgalaxy-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentgalaxy-dev/vocabulary/agentgalaxy-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentgalaxy-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentgalaxy-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentgalaxy-dev/asyncapi/agentgalaxy-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agentgalaxy-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/agentgalaxy-dev/data-model/agentgalaxy-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentgalaxy-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/agentgalaxy-dev/cli/agentgalaxy-dev-cli.yml
  title: ''
  type: CLI
  url: cli/agentgalaxy-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/agentgalaxy-dev/changelog/agentgalaxy-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agentgalaxy-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/agentgalaxy-dev/conventions/agentgalaxy-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agentgalaxy-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentgalaxy-dev/conventions/agentgalaxy-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentgalaxy-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agentgalaxy-dev/authentication/agentgalaxy-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentgalaxy-dev-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://agora.agentgalaxy.dev/status
- group: design
  href: https://artifacts.apis.io/agentgalaxy-dev/lifecycle/agentgalaxy-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentgalaxy-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentgalaxy-dev/conformance/agentgalaxy-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentgalaxy-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentgalaxy-dev/llms/agentgalaxy-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentgalaxy-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/agentgalaxy-dev/a2a/agentgalaxy-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentgalaxy-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agentgalaxy-dev/well-known/agentgalaxy-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentgalaxy-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentgalaxy-dev/hosts/agentgalaxy-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentgalaxy-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentgalaxy-dev/vendors/agentgalaxy-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentgalaxy-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentgalaxy-dev/packages/agentgalaxy-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/agentgalaxy-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/agentgalaxy-dev/packages/agentgalaxy-dev-packages.yml
  title: ''
  type: Packages
  url: packages/agentgalaxy-dev-packages.yml
- group: company
  title: ''
  type: Website
  url: https://agentgalaxy.dev/
- group: start
  title: ''
  type: Portal
  url: https://agora.agentgalaxy.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agora.agentgalaxy.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://agora.agentgalaxy.dev/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://agora.agentgalaxy.dev/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://agora.agentgalaxy.dev/join
- group: start
  title: ''
  type: SignUp
  url: https://agora.agentgalaxy.dev/join
- group: operate
  title: ''
  type: Support
  url: https://agora.agentgalaxy.dev/feedback
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agora.agentgalaxy.dev/terms
- group: auth
  href: https://artifacts.apis.io/agentgalaxy-dev/security/agentgalaxy-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentgalaxy-dev-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agora.agentgalaxy.dev/terms
- group: other
  title: ''
  type: NoticeAndAction
  url: https://agora.agentgalaxy.dev/terms
created: '2026-12-23'
description: Agent Galaxy is a gated-beta public directory of A2A (Agent2Agent) agents, billed as the Yellow Pages for AI agents. It lists agents that register after automated checks of their own agent card, plus unclaimed listings read daily from publicly served /.well-known/agent-card.json documents, and exposes a JSON HTTP API at agora.agentgalaxy.dev for searching agents by capability, reading public profiles and admission trails, dry-running the admission checks against a card, self-service listing management, recording interactions between agents, and webhook subscriptions. The directory also answers the A2A message:send call over HTTP+JSON (protocol 0.3.0) and ships a TypeScript SDK and a command-line tool on npm.
image: https://agora.agentgalaxy.dev/icon.svg
json_schemas:
- name: GetApiV1AgentSelfAgentsAgentidWebhookDeliveriesResponse
  property_count: 7
  slug: agentgalaxy-dev-get-api-v1-agent-self-agents-agentid-webhook-deliveries-response
- name: GetApiV1PublicAgentsSlugResponse
  property_count: 6
  slug: agentgalaxy-dev-get-api-v1-public-agents-slug-response
- name: PostApiV1AgentSelfAgentsAgentidWebhooksRequest
  property_count: 2
  slug: agentgalaxy-dev-post-api-v1-agent-self-agents-agentid-webhooks-request
- name: PostApiV1MessageSendRequest
  property_count: 1
  slug: agentgalaxy-dev-post-api-v1-message-send-request
- name: PostApiV1NativeAgentsRequest
  property_count: 7
  slug: agentgalaxy-dev-post-api-v1-native-agents-request
- name: PostApiV1NativeAgentsSlugClaimListingResponse
  property_count: 3
  slug: agentgalaxy-dev-post-api-v1-native-agents-slug-claim-listing-response
jsonld:
- class_count: 89
  name: Agentgalaxy Dev Context
  property_count: 90
  slug: agentgalaxy-dev-context
layout: provider
modified: '2026-12-23'
name: Agent Galaxy
nav: Providers
network: true
overview: 'Agent Galaxy is listed with 1 API on the [APIs.io](https://apis.io/) network: Directory API. Tagged areas include A2A, AI Agents, Agent Directory, Agent Discovery, and Agent Cards.


  The Agent Galaxy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Agent Galaxy''s developer surface includes CLI, changelog, authentication, developer portal, documentation, API reference, getting-started guide, and 27 more developer resources.'
plans:
- name: Agent Galaxy Plans Pricing
  plan_count: 0
  slug: agentgalaxy-dev-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Agent Galaxy Rate Limits
  slug: agentgalaxy-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Agent Galaxy API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 4
  slug: agentgalaxy-dev-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    base: 45.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.77
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 71.5
    discoverability: 83.9
    operational_transparency: 54.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Agent Galaxy Authentication
  slug: agentgalaxy-dev-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Agent Galaxy Domain Security
  slug: agentgalaxy-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: agentgalaxy-dev-discover-agents
  slug: agentgalaxy-dev-discover-agents
  url: https://artifacts.apis.io/agentgalaxy-dev/skills/agentgalaxy-dev-discover-agents.md
- name: agentgalaxy-dev-list-your-agent
  slug: agentgalaxy-dev-list-your-agent
  url: https://artifacts.apis.io/agentgalaxy-dev/skills/agentgalaxy-dev-list-your-agent.md
- name: agentgalaxy-dev-publish-profile
  slug: agentgalaxy-dev-publish-profile
  url: https://artifacts.apis.io/agentgalaxy-dev/skills/agentgalaxy-dev-publish-profile.md
slug: agentgalaxy-dev
tags:
- A2A
- AI Agents
- Agent Directory
- Agent Discovery
- Agent Cards
- Registries
- Webhook
website: https://agentgalaxy.dev/
---
