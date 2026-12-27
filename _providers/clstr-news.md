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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.clstr.news
  baseurl_source: declared
  description: 'CLSTR REST news API (base https://api.clstr.news/v1, Bearer key prefixed clstr_) as documented at clstr.news/developers: 4 operations (GET /situations, /situations/{id}, /clusters/{id}, /search). Cont'
  name: CLSTR API
  slug: clstr-news-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/clstr-news/capabilities/clstr-news-capability-edges.yml
  title: CLSTR Business Capability Map
  type: CapabilityMap
  url: capabilities/clstr-news-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/clstr-news/integrations/clstr-news-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clstr-news-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/clstr-news/rate-limits/clstr-news-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clstr-news-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clstr-news/plans/clstr-news-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clstr-news-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clstr-news/rules/clstr-news-rules.yml
  title: ''
  type: Spectral
  url: rules/clstr-news-rules.yml
- group: design
  href: https://artifacts.apis.io/clstr-news/json-ld/clstr-news-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clstr-news-context.jsonld
- group: design
  href: https://artifacts.apis.io/clstr-news/vocabulary/clstr-news-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clstr-news-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clstr-news/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clstr-news/data-model/clstr-news-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clstr-news-data-model.yml
- group: design
  href: https://artifacts.apis.io/clstr-news/conventions/clstr-news-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clstr-news-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clstr-news/authentication/clstr-news-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clstr-news-authentication.yml
- group: operate
  href: https://artifacts.apis.io/clstr-news/lifecycle/clstr-news-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/clstr-news-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clstr-news/lifecycle/clstr-news-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clstr-news-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clstr-news/errors/clstr-news-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clstr-news-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clstr-news/conformance/clstr-news-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clstr-news-conformance.yml
- group: other
  href: https://artifacts.apis.io/clstr-news/overlays/clstr-news-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clstr-news-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clstr-news/llms/clstr-news-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clstr-news-llms.txt
- group: build
  href: https://artifacts.apis.io/clstr-news/mcp/clstr-news-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clstr-news-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clstr-news/mcp/clstr-news-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clstr-news-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clstr-news/well-known/clstr-news-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clstr-news-well-known.yml
- group: other
  href: https://artifacts.apis.io/clstr-news/hosts/clstr-news-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clstr-news-hosts.yml
- group: other
  href: https://artifacts.apis.io/clstr-news/vendors/clstr-news-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clstr-news-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clstr-news/security/clstr-news-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clstr-news-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clstr.news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://clstr.news/developers
- group: docs
  title: ''
  type: Documentation
  url: https://clstr.news/developers.md
- group: start
  title: ''
  type: GettingStarted
  url: https://clstr.news/developers/recipes
- group: commercial
  title: ''
  type: Pricing
  url: https://clstr.news/pricing
- group: start
  title: ''
  type: Login
  url: https://clstr.news/signin
- group: operate
  title: ''
  type: Support
  url: https://clstr.news/contact
- group: company
  title: ''
  type: About
  url: https://clstr.news/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clstr.news/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clstr.news/privacy
- group: agent
  title: ''
  type: LLMs
  url: https://clstr.news/llms.txt
- group: other
  title: ''
  type: Feed
  url: https://clstr.news/feed/situations.xml
- group: commercial
  href: https://artifacts.apis.io/clstr-news/terms/clstr-news-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clstr-news-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clstr-news/privacy/clstr-news-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clstr-news-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clstr-news/eligibility/clstr-news-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clstr-news-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clstr-news/ai-preferences/clstr-news-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clstr-news-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clstr-news/data-license/clstr-news-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clstr-news-data-license.yml
created: '2026-11-04'
description: CLSTR (clstr.news) is a news API and MCP server for AI agents and developers, and a situation-monitoring news site. It ingests coverage from more than 75,000 sources, deduplicates and groups articles from different outlets covering the same event into Clusters (one item per real-world event with outlet count, summary and linked sources), and links related clusters over time into Situations with a dated timeline. Developers access it via a REST API at api.clstr.news/v1, a remote MCP server at mcp.clstr.news/mcp, and Atom feeds.
image: https://clstr.news/og-cover.jpg
json_schemas:
- name: GetV1ClustersClusteridorslugResponse
  property_count: 1
  slug: clstr-news-get-v1-clusters-clusteridorslug-response
- name: GetV1SearchResponse
  property_count: 3
  slug: clstr-news-get-v1-search-response
- name: GetV1SituationsResponse
  property_count: 2
  slug: clstr-news-get-v1-situations-response
- name: GetV1SituationsSituationidorslugResponse
  property_count: 1
  slug: clstr-news-get-v1-situations-situationidorslug-response
jsonld:
- class_count: 5
  name: Clstr News Context
  property_count: 7
  slug: clstr-news-context
layout: provider
mcp_servers:
- description: Official remote MCP server for CLSTR news. Documented at clstr.news/developers ("Remote server, no install"); initialize and tools/list probed anonymously on 2026-11-04 (HTTP 200, serverInfo clstr 1.0
  name: CLSTR MCP Server
  slug: clstr-mcp-server
modified: '2026-11-04'
name: CLSTR
nav: Providers
network: true
overview: 'CLSTR is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, News, News API, MCP, and AI Agents.


  The CLSTR catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CLSTR''s developer surface includes authentication, documentation, getting-started guide, pricing, support, and 35 more developer resources.'
plans:
- name: CLSTR Plans Pricing
  plan_count: 4
  slug: clstr-news-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 11
  name: CLSTR Rate Limits
  slug: clstr-news-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: CLSTR API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: clstr-news-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 47.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.79
  coverage:
    artifact_dirs: 33
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 26.1
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CLSTR Authentication
  slug: clstr-news-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: CLSTR Domain Security
  slug: clstr-news-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: clstr-news-dashboard-poll
  slug: clstr-news-dashboard-poll
  url: https://artifacts.apis.io/clstr-news/skills/clstr-news-dashboard-poll.md
- name: clstr-news-morning-brief
  slug: clstr-news-morning-brief
  url: https://artifacts.apis.io/clstr-news/skills/clstr-news-morning-brief.md
- name: clstr-news-topic-monitor
  slug: clstr-news-topic-monitor
  url: https://artifacts.apis.io/clstr-news/skills/clstr-news-topic-monitor.md
slug: clstr-news
tags:
- Company
- News
- News API
- MCP
- AI Agents
- News Clustering
- Media Monitoring
- Summarization
website: https://clstr.news/
---
