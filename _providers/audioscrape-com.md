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
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Audioscrape Agentic Access
  operation_count: 42
  slug: audioscrape-com-agentic-access
  summary_line: 42 operations · 7 acting
api_count: 1
apis:
- baseURL: https://www.audioscrape.com
  baseurl_source: declared
  description: 'Current-user introspection: plan, limits, usage'
  name: Audioscrape Account API
  slug: audioscrape-com-account-api
- baseURL: https://www.audioscrape.com
  baseurl_source: declared
  conformant_ops: 0
  description: 'Pay-as-you-go answers for AI agents over HTTP 402: a pay-as-you-go workspace balance topped up by card or Link through the Machine Payments Protocol (Stripe), and x402 (USDC per call) where the 402 of'
  name: Audioscrape Agent rail API
  slug: audioscrape-com-agent-rail-api
- baseURL: https://www.audioscrape.com
  baseurl_source: declared
  description: Create and manage API keys for programmatic access
  name: Audioscrape API Keys API
  slug: audioscrape-com-api-keys-api
- baseURL: https://www.audioscrape.com
  baseurl_source: declared
  description: Apple Podcasts and Spotify chart rankings
  name: Audioscrape Charts API
  slug: audioscrape-com-charts-api
- baseURL: https://www.audioscrape.com
  baseurl_source: declared
  description: Customer-initiated bulk export of workspace data (audio, transcripts, items, metadata) into a downloadable archive
  name: Audioscrape Data Export API
  slug: audioscrape-com-data-export-api
- baseURL: https://www.audioscrape.com
  baseurl_source: declared
  description: Convenience alias for podcast-episode items. For multi-format integrations, prefer `/api/items`.
  name: Audioscrape Episodes API
  slug: audioscrape-com-episodes-api
- baseURL: https://www.audioscrape.com
  baseurl_source: declared
  description: Universal audio items — podcast episodes, uploads, conference talks, anything with a transcript. The `source_type` field distinguishes formats.
  name: Audioscrape Items API
  slug: audioscrape-com-items-api
- baseURL: https://www.audioscrape.com
  baseurl_source: declared
  description: Named-entity search and trending topics
  name: Audioscrape Knowledge Graph API
  slug: audioscrape-com-knowledge-graph-api
- baseURL: https://www.audioscrape.com
  baseurl_source: declared
  description: 'Published content catalogs — public workspaces and published datasets. The organizational hierarchy: Library → Dataset → Item. Use these endpoints to browse content shared with everyone; for your own '
  name: Audioscrape Libraries API
  slug: audioscrape-com-libraries-api
- baseURL: https://www.audioscrape.com
  baseurl_source: declared
  description: Look up speakers and their appearances
  name: Audioscrape Persons API
  slug: audioscrape-com-persons-api
- baseURL: https://www.audioscrape.com
  baseurl_source: declared
  description: Convenience alias for items where `source_type = 'podcast_episode'`. For multi-format integrations, prefer `/api/items`.
  name: Audioscrape Podcasts API
  slug: audioscrape-com-podcasts-api
- baseURL: https://www.audioscrape.com
  baseurl_source: declared
  description: Hybrid, text, and semantic search across all audio content, regardless of source type
  name: Audioscrape Search API
  slug: audioscrape-com-search-api
- baseURL: https://www.audioscrape.com
  baseurl_source: declared
  conformant_ops: 1
  description: Service health and version
  name: Audioscrape System API
  slug: audioscrape-com-system-api
- baseURL: https://www.audioscrape.com
  baseurl_source: declared
  description: 'The canonical tenant surface: your workspace and its datasets, private included. Members-only — workspaces you don''t belong to are 404s here; browse other people''s published content via Libraries.'
  name: Audioscrape Workspaces API
  slug: audioscrape-com-workspaces-api
artifact_total: 53
common:
- group: other
  href: https://artifacts.apis.io/audioscrape-com/capabilities/audioscrape-com-capability-edges.yml
  title: Audioscrape Business Capability Map
  type: CapabilityMap
  url: capabilities/audioscrape-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/audioscrape-com/agentic-access/audioscrape-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/audioscrape-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/audioscrape-com/rate-limits/audioscrape-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/audioscrape-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/audioscrape-com/plans/audioscrape-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/audioscrape-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/audioscrape-com/rules/audioscrape-com-rules.yml
  title: ''
  type: Spectral
  url: rules/audioscrape-com-rules.yml
- group: design
  href: https://artifacts.apis.io/audioscrape-com/json-ld/audioscrape-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/audioscrape-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/audioscrape-com/vocabulary/audioscrape-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/audioscrape-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/audioscrape-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/audioscrape-com/data-model/audioscrape-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/audioscrape-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/audioscrape-com/changelog/audioscrape-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/audioscrape-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.audioscrape.com/trust
- group: auth
  href: https://artifacts.apis.io/audioscrape-com/security/audioscrape-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/audioscrape-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/audioscrape-com/authentication/audioscrape-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/audioscrape-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/audioscrape-com/errors/audioscrape-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/audioscrape-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/audioscrape-com/conformance/audioscrape-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/audioscrape-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/audioscrape-com/llms/audioscrape-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/audioscrape-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/audioscrape-com/mcp/audioscrape-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/audioscrape-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/audioscrape-com/well-known/audioscrape-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/audioscrape-com-security.txt
- group: auth
  href: https://artifacts.apis.io/audioscrape-com/well-known/audioscrape-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/audioscrape-com-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/audioscrape-com/well-known/audioscrape-com-audioscrape-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/audioscrape-com-audioscrape-security.txt
- group: agent
  href: https://artifacts.apis.io/audioscrape-com/well-known/audioscrape-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/audioscrape-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/audioscrape-com/hosts/audioscrape-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audioscrape-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/audioscrape-com/vendors/audioscrape-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audioscrape-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.audioscrape.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.audioscrape.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.audioscrape.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.audioscrape.com/changelog
- group: auth
  href: https://artifacts.apis.io/audioscrape-com/security/audioscrape-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/audioscrape-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/audioscrape-com/security/audioscrape-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/audioscrape-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/audioscrape-com/security/audioscrape-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audioscrape-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audioscrape.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.audioscrape.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.audioscrape.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.audioscrape.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.audioscrape.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.audioscrape.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.audioscrape.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.audioscrape.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.audioscrape.com/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/audioscrape
- group: start
  title: ''
  type: SignUp
  url: https://www.audioscrape.com/account
- group: commercial
  href: https://artifacts.apis.io/audioscrape-com/terms/audioscrape-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/audioscrape-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/audioscrape-com/privacy/audioscrape-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/audioscrape-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/audioscrape-com/eligibility/audioscrape-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/audioscrape-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/audioscrape-com/ai-preferences/audioscrape-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/audioscrape-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/audioscrape-com/data-license/audioscrape-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/audioscrape-com-data-license.yml
created: '2026-11-02'
description: Audioscrape provides an audio intelligence platform that enables AI agents to ingest, transcribe, attribute, and search audio content. Users can upload calls, meetings, podcasts, and public recordings, which are then processed into searchable, speaker-attributed, timestamped data. The service offers both a public corpus of over 38 million podcast episodes and private uploads, delivering results via REST API and MCP for seamless integration into AI workflows.
finops:
- has_sources: true
  method: derived
  name: Audioscrape Finops
  primary_unit: ''
  service_category: ''
  slug: audioscrape-com-finops
  template: true
image: https://www.audioscrape.com/static/images/logos/logo.png
json_schemas:
- name: AgentSearchRequest
  property_count: 6
  slug: audioscrape-com-agent-search-request
- name: AgentTranscribeRequest
  property_count: 2
  slug: audioscrape-com-agent-transcribe-request
- name: ApiKey
  property_count: 9
  slug: audioscrape-com-api-key
- name: BuyCreditRequest
  property_count: 1
  slug: audioscrape-com-buy-credit-request
- name: ChartPodcastEntry
  property_count: 8
  slug: audioscrape-com-chart-podcast-entry
- name: CreateApiKey
  property_count: 3
  slug: audioscrape-com-create-api-key
- name: DatasetDetail
  property_count: 9
  slug: audioscrape-com-dataset-detail
- name: DatasetList
  property_count: 2
  slug: audioscrape-com-dataset-list
- name: EntityDetail
  property_count: 8
  slug: audioscrape-com-entity-detail
- name: EpisodeDetail
  property_count: 4
  slug: audioscrape-com-episode-detail
- name: EpisodeList
  property_count: 4
  slug: audioscrape-com-episode-list
- name: ExportJobStatus
  property_count: 9
  slug: audioscrape-com-export-job-status
- name: HealthResponse
  property_count: 2
  slug: audioscrape-com-health-response
- name: LibraryDetail
  property_count: 9
  slug: audioscrape-com-library-detail
- name: LibraryList
  property_count: 2
  slug: audioscrape-com-library-list
- name: MeResponse
  property_count: 5
  slug: audioscrape-com-me-response
- name: PersonDetail
  property_count: 5
  slug: audioscrape-com-person-detail
- name: PersonList
  property_count: 2
  slug: audioscrape-com-person-list
- name: PodcastDetail
  property_count: 2
  slug: audioscrape-com-podcast-detail
- name: PodcastList
  property_count: 4
  slug: audioscrape-com-podcast-list
- name: PodcastRankingHistoryEntry
  property_count: 4
  slug: audioscrape-com-podcast-ranking-history-entry
- name: SearchRequest
  property_count: 6
  slug: audioscrape-com-search-request
- name: Transcript
  property_count: 4
  slug: audioscrape-com-transcript
- name: UploadFromUrl
  property_count: 6
  slug: audioscrape-com-upload-from-url
- name: UsageResponse
  property_count: 5
  slug: audioscrape-com-usage-response
- name: WorkspaceDetail
  property_count: 7
  slug: audioscrape-com-workspace-detail
- name: WorkspaceList
  property_count: 2
  slug: audioscrape-com-workspace-list
jsonld:
- class_count: 69
  name: Audioscrape Com Context
  property_count: 147
  slug: audioscrape-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.audioscrape.com requiring OAuth.
  name: Audioscrape MCP Server
  slug: audioscrape-com-mcp-yml
modified: '2026-11-02'
name: Audioscrape
nav: Providers
network: true
overview: 'Audioscrape publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Agent rail API, API Keys API, and 11 more. Tagged areas include Audio, Artificial Intelligence, Transcription, Search, and MCP.


  The Audioscrape catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Audioscrape''s developer surface includes changelog, authentication, support, documentation, API reference, getting-started guide, engineering blog, and 39 more developer resources.'
plans:
- name: Audioscrape Plans Pricing
  plan_count: 4
  slug: audioscrape-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Audioscrape Rate Limits
  slug: audioscrape-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Audioscrape API Rules
  rule_count: 68
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 10
  slug: audioscrape-com-rules
score:
  band: exemplar
  composite: 71.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.45
  coverage:
    artifact_dirs: 46
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 76.1
    developer_ergonomics: 62.1
    discoverability: 86.7
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/audioscrape-com/audioscrape-com-2026-12-08T193243.png
security:
- kind: authentication
  name: Audioscrape Authentication
  slug: audioscrape-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Audioscrape Domain Security
  slug: audioscrape-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Audioscrape Vulnerability Disclosure
  slug: audioscrape-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Audioscrape Trust Center
  slug: audioscrape-com-trust-center
  summary_line: SOC 2
skill_count: 1
skills:
- name: audioscrape-com-search
  slug: audioscrape-com-search
  url: https://artifacts.apis.io/audioscrape-com/skills/audioscrape-com-search.md
slug: audioscrape-com
tags:
- Audio
- Artificial Intelligence
- Transcription
- Search
- MCP
website: https://audioscrape.com/
---
