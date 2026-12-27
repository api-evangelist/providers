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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 57.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Fireflies.ai Agentic Access
  operation_count: 1
  slug: fireflies-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.fireflies.ai/graphql
  baseurl_source: declared
  description: Retrieve and manage meeting transcripts and their content
  name: Fireflies.ai Transcripts API
  phrasing_intents:
  - id: graphqlOperation
    intent: Run a GraphQL query or mutation on meeting data
    question: How do I pull my meeting transcripts and summaries out of Fireflies with GraphQL?
  phrasing_ops: 1
  slug: fireflies-transcripts-api
artifact_total: 30
asyncapis:
- description: ''
  name: Fireflies Webhooks
  slug: fireflies-webhooks
collections:
- collection_type: open
  name: Fireflies GraphQL AI Apps API
  slug: open-fireflies-ai-apps-api
- collection_type: open
  name: Fireflies GraphQL AI Apps Audio Upload API
  slug: open-fireflies-audio-upload-api
- collection_type: open
  name: Fireflies GraphQL AI Apps Bites API
  slug: open-fireflies-bites-api
- collection_type: open
  name: Fireflies GraphQL AI Apps Live Meetings API
  slug: open-fireflies-live-meetings-api
- collection_type: open
  name: Fireflies GraphQL AI Apps Transcripts API
  slug: open-fireflies-transcripts-api
- collection_type: open
  name: Fireflies GraphQL AI Apps Users API
  slug: open-fireflies-users-api
common:
- group: other
  href: https://artifacts.apis.io/fireflies/capabilities/fireflies-capability-edges.yml
  title: Fireflies.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/fireflies-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fireflies/agentic-access/fireflies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fireflies-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fireflies/security/fireflies-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fireflies-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fireflies/security/fireflies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fireflies-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fireflies/security/fireflies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fireflies-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fireflies/authentication/fireflies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fireflies-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://fireflies.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fireflies.ai
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/firefliesai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fireflies-inc/
- group: company
  title: ''
  type: Blog
  url: https://fireflies.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fireflies.ai/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fireflies.ai/
- group: other
  title: ''
  type: X
  url: https://twitter.com/firefliesai
- group: commercial
  href: https://artifacts.apis.io/fireflies/plans/fireflies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fireflies-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fireflies/rate-limits/fireflies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fireflies-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fireflies/finops/fireflies-finops.yml
  title: ''
  type: FinOps
  url: finops/fireflies-finops.yml
- group: design
  href: https://artifacts.apis.io/fireflies/vocabulary/fireflies-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fireflies-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fireflies/json-ld/fireflies-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/fireflies-context.jsonld
- group: other
  href: https://artifacts.apis.io/fireflies/a2a/fireflies-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fireflies-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fireflies/mcp/fireflies-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fireflies-mcp.yml
- group: build
  href: https://artifacts.apis.io/fireflies/mcp/fireflies-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fireflies-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fireflies/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fireflies/well-known/fireflies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fireflies-well-known.yml
- group: agent
  href: https://artifacts.apis.io/fireflies/llms/fireflies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fireflies-llms.txt
- group: build
  href: https://artifacts.apis.io/fireflies/packages/fireflies-packages.yml
  title: ''
  type: Packages
  url: packages/fireflies-packages.yml
- group: build
  href: https://artifacts.apis.io/fireflies/packages/fireflies-packages.yml
  title: ''
  type: SDKs
  url: packages/fireflies-packages.yml
- group: design
  href: https://artifacts.apis.io/fireflies/conventions/fireflies-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fireflies-conventions.yml
- group: design
  href: https://artifacts.apis.io/fireflies/errors/fireflies-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fireflies-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fireflies/lifecycle/fireflies-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fireflies-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/fireflies/changelog/fireflies-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fireflies-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.fireflies.ai/getting-started/whats-new
- group: auth
  href: https://artifacts.apis.io/fireflies/scopes/fireflies-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fireflies-scopes.yml
- group: design
  href: https://artifacts.apis.io/fireflies/asyncapi/fireflies-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fireflies-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fireflies/conformance/fireflies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fireflies-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.fireflies.ai/
- group: auth
  title: ''
  type: Security
  url: https://fireflies.ai/bug-bounty
- group: design
  href: https://artifacts.apis.io/fireflies/data-model/fireflies-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fireflies-data-model.yml
- group: docs
  href: https://artifacts.apis.io/fireflies/graphql/fireflies-schema.graphql
  title: ''
  type: GraphQL
  url: graphql/fireflies-schema.graphql
- group: other
  href: https://artifacts.apis.io/fireflies/overlays/fireflies-ai-apps-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fireflies-ai-apps-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fireflies/overlays/fireflies-audio-upload-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fireflies-audio-upload-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fireflies/overlays/fireflies-bites-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fireflies-bites-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fireflies/overlays/fireflies-live-meetings-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fireflies-live-meetings-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fireflies/overlays/fireflies-transcripts-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fireflies-transcripts-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fireflies/overlays/fireflies-users-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fireflies-users-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.fireflies.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fireflies.ai/graphql-api/query/transcripts
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fireflies.ai/getting-started/introduction
- group: start
  title: ''
  type: Quickstart
  url: https://docs.fireflies.ai/getting-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://guide.fireflies.ai/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fireflies.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fireflies.ai/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.fireflies.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/firefliesai
- group: commercial
  href: https://artifacts.apis.io/fireflies/terms/fireflies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fireflies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fireflies/privacy/fireflies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fireflies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fireflies/compliance/fireflies-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fireflies-compliance.yml
- group: other
  href: https://artifacts.apis.io/fireflies/eligibility/fireflies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fireflies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fireflies/ai-preferences/fireflies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fireflies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fireflies/data-license/fireflies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fireflies-data-license.yml
created: '2026-06-13'
description: Fireflies.ai is an AI meeting assistant that automatically joins video calls, records, transcribes, and summarizes meetings across platforms such as Zoom, Google Meet, and Microsoft Teams. The platform provides a GraphQL API giving developers structured access to call recordings, transcripts, summaries, action items, speaker analytics, and meeting intelligence. Teams can retrieve and search transcript data, manage meetings programmatically, and integrate meeting context into CRM, project management, and workflow automation tools. Advanced features include AskFred AI for natural language queries against meeting content, real-time transcription via a live API, webhooks for event-driven integrations, and an MCP server for connecting AI tooling directly to meeting data.
examples:
- key_count: 4
  name: Fireflies.ai Get Transcript Example
  slug: fireflies-get-transcript-example
- key_count: 4
  name: Fireflies.ai Upload Audio Example
  slug: fireflies-upload-audio-example
finops:
- has_sources: true
  method: derived
  name: Fireflies.ai Finops
  primary_unit: seat
  service_category: ''
  slug: fireflies-finops
  template: false
graphqls:
- description: 'The Fireflies.ai GraphQL API provides a single endpoint at `https://api.fireflies.ai/graphql` for querying and mutating all meeting intelligence data. The API exposes rich access to transcripts (with '
  name: Fireflies.ai GraphQL API
  slug: fireflies-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fireflies.png
json_schemas:
- name: FirefliesTranscript
  property_count: 17
  slug: fireflies-transcript
jsonld:
- class_count: 15
  name: Fireflies Context
  property_count: 70
  slug: fireflies-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.fireflies.ai over HTTP requiring OAuth; 19 tools listed.
  name: Fireflies.ai MCP Server
  slug: fireflies
modified: '2026-08-14'
name: Fireflies.ai
nav: Providers
network: true
overview: 'Fireflies.ai publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Transcripts API. Tagged areas include Artificial Intelligence, Meeting Assistant, Transcription, Summary, and Action Items.


  The Fireflies.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fireflies.ai''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, API reference, getting-started guide, and 53 more developer resources.'
plans:
- name: Fireflies.ai Plans Pricing
  plan_count: 4
  slug: fireflies-plans-pricing
- name: Fireflies.ai Price Estimates
  plan_count: 0
  slug: fireflies-price-estimates
random_paper: 33
rate_limits:
- limit_count: 0
  name: Fireflies.ai Rate Limits
  slug: fireflies-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Fireflies.ai — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: fireflies-jsonschema-spectral-rules
scopes:
- name: Fireflies.ai Scopes
  scope_count: 2
  slug: fireflies-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 72.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.77
  coverage:
    artifact_dirs: 47
    catalog_earned: 76.2
    catalog_earned_first_party: 12.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 41.7
    contract_quality: 76.7
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 72.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fireflies/fireflies-2026-06-20T181230.png
security:
- kind: authentication
  name: Fireflies.ai Authentication
  slug: fireflies-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Fireflies.ai Domain Security
  slug: fireflies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fireflies.ai Vulnerability Disclosure
  slug: fireflies-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Fireflies.ai Trust Center
  slug: fireflies-trust-center
  summary_line: SOC 2 Type II, HIPAA, GDPR
skill_count: 5
skills:
- name: Fetch Fireflies meeting intelligence
  slug: fireflies-fetch-meeting-intelligence
  url: https://artifacts.apis.io/fireflies/skills/fireflies-fetch-meeting-intelligence.md
- name: Firefliesai
  slug: fireflies-firefliesai-provider-skill
  url: https://artifacts.apis.io/fireflies/skills/fireflies-firefliesai-provider-skill.md
- name: Record and stream a live Fireflies meeting
  slug: fireflies-record-and-stream-a-live-meeting
  url: https://artifacts.apis.io/fireflies/skills/fireflies-record-and-stream-a-live-meeting.md
- name: Share and organize Fireflies meetings
  slug: fireflies-share-and-organize-meetings
  url: https://artifacts.apis.io/fireflies/skills/fireflies-share-and-organize-meetings.md
- name: Upload audio to Fireflies and await transcription
  slug: fireflies-upload-and-await-transcription
  url: https://artifacts.apis.io/fireflies/skills/fireflies-upload-and-await-transcription.md
slug: fireflies
tags:
- Artificial Intelligence
- Meeting Assistant
- Transcription
- Summary
- Action Items
- GraphQL
- Meetings
- Productivity
- Collaboration
- Conversation Intelligence
- A2A
website: https://fireflies.ai
---
