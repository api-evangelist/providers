---
access_model:
  confidence: medium
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 69.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Arcmira Agentic Access
  operation_count: 35
  slug: arcmira-agentic-access
  summary_line: 35 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.arcmira.com
  baseurl_source: declared
  description: The Channels API from Arcmira — 2 operation(s) for channels.
  name: Arcmira Channels API
  phrasing_intents:
  - id: get_channel_coverage
    intent: See what a channel's index holds
    question: How many videos of a channel are searchable, and when was the newest one indexed?
  - id: list_channel_videos
    intent: List a channel's newest indexed videos
    question: What is the latest episode of a show that is indexed?
  phrasing_ops: 2
  slug: arcmira-channels-api
- baseURL: https://api.arcmira.com
  baseurl_source: declared
  description: The Entities API from Arcmira — 3 operation(s) for entities.
  name: Arcmira Entities API
  phrasing_intents:
  - id: resolve_entity
    intent: Resolve a name to an entity id
    question: How do I turn a company name into an entity id before filtering?
  - id: get_entity
    intent: Get canonical metadata for an entity
    question: What does a brand's profile look like in the entity metadata?
  - id: get_entity_momentum
    intent: Get an entity's spoken-web heat
    question: Is a brand mentioned more or less than last period?
  phrasing_ops: 3
  slug: arcmira-entities-api
- baseURL: https://api.arcmira.com
  baseurl_source: declared
  description: The Feedback API from Arcmira — 2 operation(s) for feedback.
  name: Arcmira Feedback API
  phrasing_intents:
  - id: submit_feedback
    intent: Report a wrong result or request sources
    question: How do I tell Arcmira a search result was wrong?
  - id: get_feedback
    intent: Check a feedback submission's review status
    question: Has my feedback been reviewed yet?
  phrasing_ops: 2
  slug: arcmira-feedback-api
- baseURL: https://api.arcmira.com
  baseurl_source: declared
  description: The Mentions API from Arcmira — 2 operation(s) for mentions.
  name: Arcmira Mentions API
  phrasing_intents:
  - id: list_mentions
    intent: Search where an entity is mentioned
    question: Where is a person or brand mentioned across indexed videos and podcasts?
  - id: count_mentions
    intent: Count how often channels mention entities
    question: Which channels mention a given brand most often?
  phrasing_ops: 2
  slug: arcmira-mentions-api
- baseURL: https://api.arcmira.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Meta API from Arcmira — 6 operation(s) for meta.
  name: Arcmira Meta API
  phrasing_intents:
  - id: get_health
    intent: Check the API is up
    question: Is the Arcmira API up right now?
  - id: get_openapi_document
    intent: Get the OpenAPI document
    question: Where can I download the OpenAPI document for the transcript API?
  - id: get_me
    intent: See who my API key belongs to
    question: Which account and role does my current API key belong to?
  - id: update_my_settings
    intent: Set account-wide transcript defaults
    question: How do I change the default transcript settings for my whole account?
  - id: create_signup
    intent: Start a new account signup
    question: How do I sign up for a new Arcmira account without a login?
  - id: verify_signup
    intent: Complete a signup with a verification code
    question: How do I turn a verification code into an account key?
  phrasing_ops: 6
  slug: arcmira-meta-api
- baseURL: https://api.arcmira.com
  baseurl_source: declared
  description: The Monitors API from Arcmira — 7 operation(s) for monitors.
  name: Arcmira Monitors API
  phrasing_intents:
  - id: list_monitors
    intent: List monitors and their alerts
    question: Which monitors exist on my account and how many alerts have they had this month?
  - id: create_monitor
    intent: Create a monitor
    question: How do I set up a monitor that sends alerts to a webhook URL?
  - id: update_monitor
    intent: Update a monitor's settings
    question: How do I pause a monitor without deleting it?
  - id: delete_monitor
    intent: Delete a monitor and its trackers
    question: How do I delete a monitor and all the trackers inside it?
  - id: rotate_monitor_webhook_secret
    intent: Rotate a monitor's webhook signing secret
    question: How do I rotate the webhook signing secret for a monitor?
  - id: list_monitor_trackers
    intent: List the trackers in a monitor
    question: Which trackers are attached to a monitor?
  - id: add_monitor_trackers
    intent: Move existing trackers into a monitor
    question: How do I move trackers I already own into a monitor?
  - id: list_monitor_alerts
    intent: List recent alerts from a monitor
    question: What alerts has a monitor fired recently?
  phrasing_ops: 10
  slug: arcmira-monitors-api
- baseURL: https://api.arcmira.com
  baseurl_source: declared
  description: The Recommendations API from Arcmira — 2 operation(s) for recommendations.
  name: Arcmira Recommendations API
  phrasing_intents:
  - id: list_recommendations
    intent: Search commercial mentions across media
    question: How do I find every sponsored mention of a company in a video?
  - id: list_channel_sponsors
    intent: List recurring sponsors of a channel
    question: Which brands sponsor a channel most often?
  phrasing_ops: 2
  slug: arcmira-recommendations-api
- baseURL: https://api.arcmira.com
  baseurl_source: declared
  description: The Search API from Arcmira — 1 operation(s) for search.
  name: Arcmira Search API
  phrasing_intents:
  - id: search
    intent: Search spoken passages about a topic
    question: How do I find every time a brand was mentioned in a podcast?
  phrasing_ops: 1
  slug: arcmira-search-api
- baseURL: https://api.arcmira.com
  baseurl_source: declared
  description: The Trackers API from Arcmira — 3 operation(s) for trackers.
  name: Arcmira Trackers API
  phrasing_intents:
  - id: list_trackers
    intent: List trackers
    question: Which entities am I currently tracking?
  - id: update_tracker
    intent: Update a tracker
    question: Can I pause a tracker without deleting it?
  - id: delete_tracker
    intent: Delete a tracker
    question: Can I permanently remove a tracker?
  - id: list_tracker_alerts
    intent: List recent alerts for a tracker
    question: What alerts has a tracker fired recently?
  phrasing_ops: 4
  slug: arcmira-trackers-api
- baseURL: https://api.arcmira.com
  baseurl_source: declared
  description: The Transcriptions API from Arcmira — 1 operation(s) for transcriptions.
  name: Arcmira Transcriptions API
  phrasing_intents:
  - id: list_transcriptions
    intent: List my transcription requests
    question: Which videos have I requested transcripts for?
  phrasing_ops: 1
  slug: arcmira-transcriptions-api
- baseURL: https://api.arcmira.com
  baseurl_source: declared
  description: The Transcripts API from Arcmira — 2 operation(s) for transcripts.
  name: Arcmira Transcripts API
  phrasing_intents:
  - id: get_transcript
    intent: Read a video's transcript
    question: How do I get the full transcript of a YouTube video?
  - id: quote_transcription
    intent: Quote the cost of a Premium transcript
    question: How many credits would a full Premium transcript of this video use?
  phrasing_ops: 2
  slug: arcmira-transcripts-api
artifact_total: 51
common:
- group: agent
  href: https://artifacts.apis.io/arcmira/agentic-access/arcmira-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arcmira-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/arcmira/finops/arcmira-finops.yml
  title: ''
  type: FinOps
  url: finops/arcmira-finops.yml
- group: build
  href: https://artifacts.apis.io/arcmira/mcp/arcmira-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/arcmira-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/arcmira/integrations/arcmira-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/arcmira-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arcmira/capabilities/arcmira-capability-edges.yml
  title: Arcmira Business Capability Map
  type: CapabilityMap
  url: capabilities/arcmira-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/arcmira/plans/arcmira-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arcmira-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arcmira/rules/arcmira-rules.yml
  title: ''
  type: Spectral
  url: rules/arcmira-rules.yml
- group: design
  href: https://artifacts.apis.io/arcmira/json-ld/arcmira-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arcmira-context.jsonld
- group: design
  href: https://artifacts.apis.io/arcmira/vocabulary/arcmira-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arcmira-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/arcmira/data-model/arcmira-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arcmira-data-model.yml
- group: build
  href: https://artifacts.apis.io/arcmira/cli/arcmira-cli.yml
  title: ''
  type: CLI
  url: cli/arcmira-cli.yml
- group: operate
  href: https://artifacts.apis.io/arcmira/changelog/arcmira-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/arcmira-changelog.yml
- group: design
  href: https://artifacts.apis.io/arcmira/conventions/arcmira-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/arcmira-conventions.yml
- group: design
  href: https://artifacts.apis.io/arcmira/conventions/arcmira-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arcmira-conventions.yml
- group: auth
  href: https://artifacts.apis.io/arcmira/authentication/arcmira-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arcmira-authentication.yml
- group: design
  href: https://artifacts.apis.io/arcmira/errors/arcmira-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arcmira-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arcmira/conformance/arcmira-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arcmira-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arcmira/llms/arcmira-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcmira-llms.txt
- group: other
  href: https://artifacts.apis.io/arcmira/a2a/arcmira-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/arcmira-a2a.yml
- group: agent
  href: https://artifacts.apis.io/arcmira/well-known/arcmira-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arcmira-well-known.yml
- group: other
  href: https://artifacts.apis.io/arcmira/hosts/arcmira-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arcmira-hosts.yml
- group: other
  href: https://artifacts.apis.io/arcmira/vendors/arcmira-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arcmira-vendors.yml
- group: build
  href: https://artifacts.apis.io/arcmira/packages/arcmira-packages.yml
  title: ''
  type: SDKs
  url: packages/arcmira-packages.yml
- group: build
  href: https://artifacts.apis.io/arcmira/packages/arcmira-packages.yml
  title: ''
  type: Packages
  url: packages/arcmira-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arcmira.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arcmira.com/privacy
- group: start
  title: ''
  type: Login
  url: https://arcmira.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://arcmira.com/docs/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://arcmira.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://arcmira.com/agent-setup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://arcmira.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://arcmira.com/docs/api-reference/search/retrieve-spoken-transcript-slices-for-one-topic
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arcmira
- group: auth
  href: https://artifacts.apis.io/arcmira/security/arcmira-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcmira-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arcmira.com
- group: docs
  title: ''
  type: Documentation
  url: https://arcmira.com/docs
- group: agent
  href: https://artifacts.apis.io/arcmira/mcp/arcmira-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arcmira-mcp.yml
- group: agent
  title: 'Arcmira: YouTube Transcript Search (remote MCP, OAuth or account bearer key)'
  type: MCPServer
  url: https://mcp.arcmira.com/mcp
- group: agent
  title: ''
  type: MCPServerCard
  url: https://mcp.arcmira.com/.well-known/mcp/server-card.json
- group: auth
  title: ''
  type: OAuthProtectedResource
  url: https://mcp.arcmira.com/.well-known/oauth-protected-resource
- group: agent
  title: Arcmira documentation MCP server (public)
  type: MCPServer
  url: https://arcmira.com/docs/mcp
- group: agent
  href: https://artifacts.apis.io/arcmira/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: Usage and billing (credits, on-demand budget, rate limits)
  type: Documentation
  url: https://arcmira.com/docs/usage-and-billing
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://api.arcmira.com/v1/openapi.json
- group: commercial
  href: https://artifacts.apis.io/arcmira/terms/arcmira-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arcmira-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arcmira/privacy/arcmira-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arcmira-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arcmira/eligibility/arcmira-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arcmira-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arcmira/ai-preferences/arcmira-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arcmira-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arcmira/data-license/arcmira-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arcmira-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/arcmira/mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/arcmira/hermes-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/arcmira/arcmira
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://arcmira.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://arcmira.com/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.arcmira.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.arcmira.com/.well-known/skills/index.json
created: '2026-10-03'
description: Arcmira provides AI-powered search of YouTube transcript data, enabling developers to retrieve timestamped passages, speaker mentions, sponsors, and ad reads. Their platform offers JavaScript and Python SDKs, a CLI, and an OAuth-enabled remote MCP for integrating spoken web insights into applications. The service includes monitoring capabilities and commercial intelligence features, targeting developers building conversational AI and analytics tools.
finops:
- has_sources: true
  method: derived
  name: Arcmira Finops
  primary_unit: ''
  service_category: ''
  slug: arcmira-finops
  template: true
image: https://arcmira.com/arcmira-cover.png?v=20261002
json_schemas:
- name: AlertListResponse
  property_count: 3
  slug: arcmira-alert-list-response
- name: ChannelCoverageResponse
  property_count: 2
  slug: arcmira-channel-coverage-response
- name: ChannelSponsorsResponse
  property_count: 4
  slug: arcmira-channel-sponsors-response
- name: ChannelVideosResponse
  property_count: 12
  slug: arcmira-channel-videos-response
- name: EntityMomentumResponse
  property_count: 9
  slug: arcmira-entity-momentum-response
- name: FeedbackReadbackResponse
  property_count: 7
  slug: arcmira-feedback-readback-response
- name: FeedbackResponse
  property_count: 8
  slug: arcmira-feedback-response
- name: MeResponse
  property_count: 12
  slug: arcmira-me-response
- name: MentionCountsResponse
  property_count: 10
  slug: arcmira-mention-counts-response
- name: MergeSuggestionChange
  property_count: 5
  slug: arcmira-merge-suggestion-change
- name: MessageResponse
  property_count: 1
  slug: arcmira-message-response
- name: MissedAlertChange
  property_count: 3
  slug: arcmira-missed-alert-change
- name: MonitorListResponse
  property_count: 1
  slug: arcmira-monitor-list-response
- name: MonitorMutationResponse
  property_count: 2
  slug: arcmira-monitor-mutation-response
- name: MonitorTrackersResponse
  property_count: 2
  slug: arcmira-monitor-trackers-response
- name: SlackIntegrationListResponse
  property_count: 1
  slug: arcmira-slack-integration-list-response
- name: TrackerListResponse
  property_count: 2
  slug: arcmira-tracker-list-response
- name: TrackerMutationResponse
  property_count: 2
  slug: arcmira-tracker-mutation-response
- name: TranscriptResponse
  property_count: 16
  slug: arcmira-transcript-response
- name: TranscriptSearchResponse
  property_count: 13
  slug: arcmira-transcript-search-response
- name: TranscriptionListResponse
  property_count: 3
  slug: arcmira-transcription-list-response
- name: WebhookSecretRotateResponse
  property_count: 3
  slug: arcmira-webhook-secret-rotate-response
- name: WrongClassificationChange
  property_count: 1
  slug: arcmira-wrong-classification-change
- name: WrongEntityChange
  property_count: 3
  slug: arcmira-wrong-entity-change
jsonld:
- class_count: 68
  name: Arcmira Context
  property_count: 249
  slug: arcmira-context
layout: provider
mcp_servers:
- description: 'Arcmira runs two remote MCP servers. The research server "Arcmira: YouTube Transcript Search" (io.github.arcmira/arcmira, version 0.10.14) is at https://mcp.arcmira.com/mcp over Streamable HTTP and re'
  name: Arcmira MCP Server
  slug: io-github-arcmira-arcmira
- description: ''
  name: Arcmira documentation MCP server (public)
  slug: arcmira-documentation-mcp-server-public
modified: '2026-10-05'
name: Arcmira
nav: Providers
network: true
overview: 'Arcmira publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Channels API, Entities API, Feedback API, and 8 more. Tagged areas include Artificial Intelligence, Search, YouTube, Transcripts, and SDK.


  The Arcmira catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arcmira''s developer surface includes CLI, changelog, authentication, pricing, getting-started guide, API reference, documentation, and 49 more developer resources.'
plans:
- name: Arcmira Plans Pricing
  plan_count: 4
  slug: arcmira-plans-pricing
- name: Arcmira Price Estimates
  plan_count: 1
  slug: arcmira-price-estimates
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Arcmira API Rules
  rule_count: 18
  severity_counts:
    error: 12
    hint: 0
    info: 3
    warn: 3
  slug: arcmira-rules
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 64.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.58
  coverage:
    artifact_dirs: 41
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 86.2
    developer_ergonomics: 72.1
    discoverability: 85.0
    operational_transparency: 19.0
  previous_composite: 68.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/arcmira/arcmira-2026-10-11T100202.png
security:
- kind: authentication
  name: Arcmira Authentication
  slug: arcmira-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Arcmira Domain Security
  slug: arcmira-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: company-watch
  slug: arcmira-company-watch
  url: https://artifacts.apis.io/arcmira/skills/arcmira-company-watch.md
- name: compare-shows
  slug: arcmira-compare-shows
  url: https://artifacts.apis.io/arcmira/skills/arcmira-compare-shows.md
- name: find-quotes
  slug: arcmira-find-quotes
  url: https://artifacts.apis.io/arcmira/skills/arcmira-find-quotes.md
- name: person-research
  slug: arcmira-person-research
  url: https://artifacts.apis.io/arcmira/skills/arcmira-person-research.md
- name: sponsor-research
  slug: arcmira-sponsor-research
  url: https://artifacts.apis.io/arcmira/skills/arcmira-sponsor-research.md
- name: arcmira
  slug: arcmira
  url: https://artifacts.apis.io/arcmira/skills/arcmira.md
slug: arcmira
tags:
- Artificial Intelligence
- Search
- YouTube
- Transcripts
- SDK
website: https://arcmira.com
---
