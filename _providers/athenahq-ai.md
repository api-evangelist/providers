---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 2
  name: AthenaHQ Agentic Access
  operation_count: 117
  slug: athenahq-ai-agentic-access
  summary_line: 117 operations · 54 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.athenahq.ai
  baseurl_source: declared
  description: The AI Access API from AthenaHQ — 1 operation(s) for ai access.
  name: AthenaHQ AI Access API
  slug: athenahq-ai-ai-access-api
- baseURL: https://api.athenahq.ai
  baseurl_source: declared
  description: The AI Search Value API from AthenaHQ — 1 operation(s) for ai search value.
  name: AthenaHQ AI Search Value API
  slug: athenahq-ai-ai-search-value-api
- baseURL: https://api.athenahq.ai
  baseurl_source: declared
  description: The Analytics API from AthenaHQ — 1 operation(s) for analytics.
  name: AthenaHQ Analytics API
  slug: athenahq-ai-analytics-api
- baseURL: https://api.athenahq.ai
  baseurl_source: declared
  description: The Attributes API from AthenaHQ — 5 operation(s) for attributes.
  name: AthenaHQ Attributes API
  slug: athenahq-ai-attributes-api
- baseURL: https://api.athenahq.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Core API operations for managing websites and prompts
  name: AthenaHQ Basics API
  slug: athenahq-ai-basics-api
- baseURL: https://api.athenahq.ai
  baseurl_source: declared
  description: Billing and credits endpoints for managing usage
  name: AthenaHQ Billing API
  slug: athenahq-ai-billing-api
- baseURL: https://api.athenahq.ai
  baseurl_source: declared
  description: Endpoints for accessing Content Hub data — tabs, tracked URLs, and per-URL prompt breakdowns.
  name: AthenaHQ Content API
  slug: athenahq-ai-content-api
- baseURL: https://api.athenahq.ai
  baseurl_source: declared
  description: Endpoints for managing groups of websites
  name: AthenaHQ Groups API
  slug: athenahq-ai-groups-api
- baseURL: https://api.athenahq.ai
  baseurl_source: declared
  description: Endpoints for reading the brand Knowledge Base — approved brand facts and the pillars that organize them.
  name: AthenaHQ Knowledge Base API
  slug: athenahq-ai-knowledge-base-api
- baseURL: https://api.athenahq.ai
  baseurl_source: declared
  description: Metrics and analytics endpoints for tracking AI visibility
  name: AthenaHQ Metrics API
  slug: athenahq-ai-metrics-api
- baseURL: https://api.athenahq.ai
  baseurl_source: declared
  description: Endpoints for accessing pitch workspace reports — org-scoped pitch runs with competitors, prompts, attributes, and aggregate metrics.
  name: AthenaHQ Pitch Workspace API
  slug: athenahq-ai-pitch-workspace-api
- baseURL: https://api.athenahq.ai
  baseurl_source: declared
  description: The SEO Recommendations API from AthenaHQ — 2 operation(s) for seo recommendations.
  name: AthenaHQ SEO Recommendations API
  slug: athenahq-ai-seo-recommendations-api
- baseURL: https://api.athenahq.ai
  baseurl_source: declared
  description: The Sources API from AthenaHQ — 2 operation(s) for sources.
  name: AthenaHQ Sources API
  slug: athenahq-ai-sources-api
- baseURL: https://api.athenahq.ai
  baseurl_source: declared
  description: Endpoints for managing team members and invitations
  name: AthenaHQ Team Management API
  slug: athenahq-ai-team-management-api
artifact_total: 54
common:
- group: other
  href: https://artifacts.apis.io/athenahq-ai/capabilities/athenahq-ai-capability-edges.yml
  title: AthenaHQ Business Capability Map
  type: CapabilityMap
  url: capabilities/athenahq-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/athenahq-ai/agentic-access/athenahq-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/athenahq-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/athenahq-ai/rules/athenahq-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/athenahq-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/athenahq-ai/json-ld/athenahq-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/athenahq-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/athenahq-ai/vocabulary/athenahq-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/athenahq-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/athenahq-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/athenahq-ai/data-model/athenahq-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/athenahq-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/athenahq-ai/security/athenahq-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/athenahq-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/athenahq-ai/errors/athenahq-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/athenahq-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/athenahq-ai/conformance/athenahq-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/athenahq-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/athenahq-ai/llms/athenahq-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/athenahq-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/athenahq-ai/a2a/athenahq-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/athenahq-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/athenahq-ai/mcp/athenahq-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/athenahq-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/athenahq-ai/well-known/athenahq-ai-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/athenahq-ai-status-security.txt
- group: auth
  href: https://artifacts.apis.io/athenahq-ai/well-known/athenahq-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/athenahq-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/athenahq-ai/well-known/athenahq-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/athenahq-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/athenahq-ai/hosts/athenahq-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/athenahq-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/athenahq-ai/vendors/athenahq-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/athenahq-ai-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.athenahq.ai/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/athenahq-ai/security/athenahq-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/athenahq-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/athenahq-ai/security/athenahq-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/athenahq-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://athenahq.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://athenahq.ai/platform
- group: docs
  title: ''
  type: Documentation
  url: https://athenahq.ai/platform
- group: start
  title: ''
  type: GettingStarted
  url: https://athenahq.ai/demo
- group: commercial
  title: ''
  type: Pricing
  url: https://athenahq.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://athenahq.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://status.athenahq.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.athenahq.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://athenahq.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://athenahq.ai/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.athenahq.ai/login
- group: commercial
  href: https://artifacts.apis.io/athenahq-ai/terms/athenahq-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/athenahq-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/athenahq-ai/privacy/athenahq-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/athenahq-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/athenahq-ai/compliance/athenahq-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/athenahq-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/athenahq-ai/eligibility/athenahq-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/athenahq-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/athenahq-ai/ai-preferences/athenahq-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/athenahq-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/athenahq-ai/data-license/athenahq-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/athenahq-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.athenahq.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.athenahq.ai/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.athenahq.ai/api/mcp
  - status: null
    url: https://docs.athenahq.ai/mcp
  - status: 403
    url: https://status.athenahq.ai/mcp
  - status: 200
    url: https://athenahq.ai/
  reason: partner-login
  state: gated
created: '2026-11-01'
description: AthenaHQ provides an AI‑search optimization platform that helps brands monitor, understand and act on how artificial‑intelligence driven search engines surface their content. The SaaS solution offers visibility dashboards, citation tracking, prompt intelligence, competitive analysis, and automated content recommendations across major LLMs such as ChatGPT, Claude, Gemini and others. Enterprise teams use AthenaHQ to improve brand presence in AI‑generated answers, increase share‑of‑voice, and drive measurable pipeline growth. The platform serves customers in retail, finance, healthcare, travel and many other industries, and is built for scalability and governance.
image: https://athenahq.ai/share/ogp.png
json_schemas:
- name: AIAccessCheckResponse
  property_count: 3
  slug: athenahq-ai-aiaccess-check-response
- name: ApiFilters
  property_count: 9
  slug: athenahq-ai-api-filters
- name: AttributeMetric
  property_count: 6
  slug: athenahq-ai-attribute-metric
- name: AttributeObservation
  property_count: 12
  slug: athenahq-ai-attribute-observation
- name: AttributeObservationsRequest
  property_count: 8
  slug: athenahq-ai-attribute-observations-request
- name: Attribute
  property_count: 3
  slug: athenahq-ai-attribute
- name: AttributeTimeSeriesEntry
  property_count: 7
  slug: athenahq-ai-attribute-time-series-entry
- name: BrandFactIngestOutcome
  property_count: 5
  slug: athenahq-ai-brand-fact-ingest-outcome
- name: BrandFact
  property_count: 9
  slug: athenahq-ai-brand-fact
- name: BrandFactSearchResult
  property_count: 6
  slug: athenahq-ai-brand-fact-search-result
- name: BulkInviteRequest
  property_count: 8
  slug: athenahq-ai-bulk-invite-request
- name: CancelSubscriptionRequest
  property_count: 2
  slug: athenahq-ai-cancel-subscription-request
- name: CompetitorAttributeMetric
  property_count: 8
  slug: athenahq-ai-competitor-attribute-metric
- name: ContentDetailResponse
  property_count: 26
  slug: athenahq-ai-content-detail-response
- name: ContentListRequest
  property_count: 7
  slug: athenahq-ai-content-list-request
- name: CreateGroupRequest
  property_count: 4
  slug: athenahq-ai-create-group-request
- name: CreatedGroup
  property_count: 7
  slug: athenahq-ai-created-group
- name: CreditsResponse
  property_count: 1
  slug: athenahq-ai-credits-response
- name: Group
  property_count: 7
  slug: athenahq-ai-group
- name: KnowledgeBasePillar
  property_count: 7
  slug: athenahq-ai-knowledge-base-pillar
- name: PitchReport
  property_count: 6
  slug: athenahq-ai-pitch-report
- name: PitchSummary
  property_count: 9
  slug: athenahq-ai-pitch-summary
- name: Prompt
  property_count: 10
  slug: athenahq-ai-prompt
- name: Response
  property_count: 15
  slug: athenahq-ai-response
- name: ShoppingMetricsData
  property_count: 9
  slug: athenahq-ai-shopping-metrics-data
- name: SourcePagesListRequest
  property_count: 9
  slug: athenahq-ai-source-pages-list-request
- name: SourcePagesListResponse
  property_count: 2
  slug: athenahq-ai-source-pages-list-response
- name: SourcesListRequest
  property_count: 9
  slug: athenahq-ai-sources-list-request
- name: SourcesListResponse
  property_count: 2
  slug: athenahq-ai-sources-list-response
- name: SubscriptionProduct
  property_count: 7
  slug: athenahq-ai-subscription-product
- name: UpdateGroupRequest
  property_count: 5
  slug: athenahq-ai-update-group-request
jsonld:
- class_count: 120
  name: Athenahq Ai Context
  property_count: 278
  slug: athenahq-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.athenahq.ai requiring an API key.
  name: AthenaHQ MCP Server
  slug: athenahq-ai-mcp-yml
modified: '2026-11-01'
name: AthenaHQ
nav: Providers
network: true
overview: 'AthenaHQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including AI Access API, AI Search Value API, Analytics API, and 11 more. Tagged areas include Artificial Intelligence, Marketing, Search, Platform, and Enterprise.


  The AthenaHQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AthenaHQ''s developer surface includes API reference, documentation, getting-started guide, pricing, engineering blog, support, signup flow, and 33 more developer resources.'
plans:
- name: AthenaHQ Plans Pricing
  plan_count: 0
  slug: athenahq-ai-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: AthenaHQ API Rules
  rule_count: 72
  severity_counts:
    error: 51
    hint: 0
    info: 7
    warn: 14
  slug: athenahq-ai-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 5.96
      facet: upsert
      mean: 7.06
      score: 66.7
      weight: 0.1
    base: 52.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.78
  coverage:
    artifact_dirs: 45
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 77.7
    developer_ergonomics: 50.5
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 66.7
screenshot: https://apis.io/screenshots/athenahq-ai/athenahq-ai-2026-12-08T193136.png
security:
- kind: authentication
  name: AthenaHQ Authentication
  slug: athenahq-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AthenaHQ Domain Security
  slug: athenahq-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AthenaHQ Vulnerability Disclosure
  slug: athenahq-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: list-content
  slug: athenahq-ai-list-content
  url: https://artifacts.apis.io/athenahq-ai/skills/athenahq-ai-list-content.md
slug: athenahq-ai
tags:
- Artificial Intelligence
- Marketing
- Search
- Platform
- Enterprise
website: https://athenahq.ai/
---
