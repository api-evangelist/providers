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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Holistic Care — THC Open Mindfulness API Agentic Access
  operation_count: 17
  slug: theholisticcare-agentic-access
  summary_line: 17 operations
api_count: 2
apis:
- description: A free, public, read‑only REST API exposing structured mindfulness resources such as research citations, glossary, games, audio practices, and blog excerpts.
  name: THC Open Mindfulness Resources API
  slug: thc-open-mindfulness-resources-api
- baseURL: https://api.theholisticcare.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Health API from The Holistic Care — THC Open Mindfulness API — 1 operation(s) for health.
  name: The Holistic Care — THC Open Mindfulness API Health API
  slug: theholisticcare-health-api
- baseURL: https://api.theholisticcare.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Resources API from The Holistic Care — THC Open Mindfulness API — 1 operation(s) for resources.
  name: The Holistic Care — THC Open Mindfulness API Resources API
  slug: theholisticcare-resources-api
- baseURL: https://api.theholisticcare.com
  baseurl_source: spec
  description: The Search API from The Holistic Care — THC Open Mindfulness API — 1 operation(s) for search.
  name: The Holistic Care — THC Open Mindfulness API Search API
  slug: theholisticcare-search-api
- baseURL: https://api.theholisticcare.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Blog API from The Holistic Care — THC Open Mindfulness API — 2 operation(s) for blog.
  name: The Holistic Care — THC Open Mindfulness API Blog API
  slug: theholisticcare-blog-api
- baseURL: https://api.theholisticcare.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Categories API from The Holistic Care — THC Open Mindfulness API — 1 operation(s) for categories.
  name: The Holistic Care — THC Open Mindfulness API Categories API
  slug: theholisticcare-categories-api
- baseURL: https://api.theholisticcare.com
  baseurl_source: spec
  conformant_ops: 2
  description: The Glossary API from The Holistic Care — THC Open Mindfulness API — 2 operation(s) for glossary.
  name: The Holistic Care — THC Open Mindfulness API Glossary API
  slug: theholisticcare-glossary-api
- baseURL: https://api.theholisticcare.com
  baseurl_source: spec
  conformant_ops: 2
  description: The Mindfulness Games API from The Holistic Care — THC Open Mindfulness API — 2 operation(s) for mindfulness games.
  name: The Holistic Care — THC Open Mindfulness API Mindfulness Games API
  slug: theholisticcare-mindfulness-games-api
- baseURL: https://api.theholisticcare.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Panchavikas API from The Holistic Care — THC Open Mindfulness API — 1 operation(s) for panchavikas.
  name: The Holistic Care — THC Open Mindfulness API Panchavikas API
  slug: theholisticcare-panchavikas-api
- baseURL: https://api.theholisticcare.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Practices API from The Holistic Care — THC Open Mindfulness API — 2 operation(s) for practices.
  name: The Holistic Care — THC Open Mindfulness API Practices API
  slug: theholisticcare-practices-api
- baseURL: https://api.theholisticcare.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Whitepapers API from The Holistic Care — THC Open Mindfulness API — 2 operation(s) for whitepapers.
  name: The Holistic Care — THC Open Mindfulness API Whitepapers API
  slug: theholisticcare-whitepapers-api
- description: Production remote MCP server (streamable HTTP, serverInfo thc-open-mindfulness "THC Open Mindfulness MCP" 1.0.0) with seven read-only, unauthenticated tools (search_mindfulness_resources, get_mindfuln
  name: THC Open Mindfulness MCP Server
  slug: thc-open-mindfulness-mcp-server
- baseURL: https://api.theholisticcare.com
  baseurl_source: declared
  description: The Podcast API from The Holistic Care — THC Open Mindfulness API — 2 operation(s) for podcast.
  name: The Holistic Care — THC Open Mindfulness API Podcast API
  slug: theholisticcare-podcast-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/theholisticcare/capabilities/theholisticcare-capability-edges.yml
  title: The Holistic Care — THC Open Mindfulness API Business Capability Map
  type: CapabilityMap
  url: capabilities/theholisticcare-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/theholisticcare/security/theholisticcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theholisticcare-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/theholisticcare/mcp/theholisticcare-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/theholisticcare-mcp.yml
- group: agent
  href: https://artifacts.apis.io/theholisticcare/llms/theholisticcare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theholisticcare-llms.txt
- group: operate
  href: https://artifacts.apis.io/theholisticcare/rate-limits/theholisticcare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/theholisticcare-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/theholisticcare/agentic-access/theholisticcare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/theholisticcare-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://api.theholisticcare.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.theholisticcare.com/developers
- group: other
  title: Provider-hosted APIs.json
  type: APIsJson
  url: https://api.theholisticcare.com/apis.json
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://api.theholisticcare.com/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://api.theholisticcare.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.theholisticcare.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.theholisticcare.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theholisticcare.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theholisticcare.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.theholisticcare.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.theholisticcare.com/login
- group: commercial
  href: https://artifacts.apis.io/theholisticcare/terms/theholisticcare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/theholisticcare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/theholisticcare/privacy/theholisticcare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/theholisticcare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/theholisticcare/eligibility/theholisticcare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/theholisticcare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/theholisticcare/ai-preferences/theholisticcare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/theholisticcare-ai-preferences.yml
created: '2026-09-28'
description: The THC Open Mindfulness Resources API, provided by The Holistic Care, offers a free, public, read‑only REST API delivering a comprehensive collection of mindfulness resources. It includes research‑backed citations, an extensive glossary, sixteen interactive mindfulness games, one‑hundred eleven guided audio practices, and excerpts from over five hundred twenty‑seven blog posts. The API requires no authentication, API key, or cost, and supports searching and browsing across all resource families via the /v1/resources and /v1/search endpoints, enabling developers to integrate mindfulness content into applications effortlessly.
json_schemas:
- name: BlogPostDetailResponse
  property_count: 2
  slug: theholisticcare-blog-post-detail-response
- name: BlogPostListResponse
  property_count: 3
  slug: theholisticcare-blog-post-list-response
- name: CategoriesResponse
  property_count: 2
  slug: theholisticcare-categories-response
- name: CitationDetailResponse
  property_count: 2
  slug: theholisticcare-citation-detail-response
- name: CitationListResponse
  property_count: 3
  slug: theholisticcare-citation-list-response
- name: GameDetailResponse
  property_count: 2
  slug: theholisticcare-game-detail-response
- name: GameListResponse
  property_count: 3
  slug: theholisticcare-game-list-response
- name: GlossaryDetailResponse
  property_count: 2
  slug: theholisticcare-glossary-detail-response
- name: GlossaryListResponse
  property_count: 3
  slug: theholisticcare-glossary-list-response
- name: HealthResponse
  property_count: 3
  slug: theholisticcare-health-response
- name: PanchaVikasResourceListResponse
  property_count: 2
  slug: theholisticcare-pancha-vikas-resource-list-response
- name: PracticeDetailResponse
  property_count: 2
  slug: theholisticcare-practice-detail-response
- name: PracticeListResponse
  property_count: 3
  slug: theholisticcare-practice-list-response
- name: ResourceListResponse
  property_count: 3
  slug: theholisticcare-resource-list-response
jsonld:
- class_count: 26
  name: Theholisticcare Context
  property_count: 52
  slug: theholisticcare-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.theholisticcare.com.
  name: The Holistic Care — THC Open Mindfulness API MCP Server
  slug: theholisticcare-mcp-yml
modified: '2026-10-05'
name: The Holistic Care — THC Open Mindfulness API
nav: Providers
network: true
overview: 'The Holistic Care — THC Open Mindfulness API publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including THC Open Mindfulness Resources API, Health API, Resources API, and 10 more. Tagged areas include Mindfulness, Education, Health, OpenAPI, and Public APIs.


  The The Holistic Care — THC Open Mindfulness API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The Holistic Care — THC Open Mindfulness API''s developer surface includes documentation, engineering blog, support, signup flow, and 17 more developer resources.'
random_paper: 35
rate_limits:
- limit_count: 1
  name: The Holistic Care — THC Open Mindfulness API Rate Limits
  slug: theholisticcare-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: The Holistic Care — THC Open Mindfulness API API Rules
  rule_count: 54
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 6
  slug: theholisticcare-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 43.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.11
  coverage:
    artifact_dirs: 30
    catalog_earned: 62.5
    catalog_earned_first_party: 8.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 70.9
    developer_ergonomics: 25.6
    discoverability: 70.0
    operational_transparency: 23.8
  previous_composite: 43.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 83.3
      total: 12
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/theholisticcare/theholisticcare-2026-10-11T130846.png
security:
- kind: domain-security
  name: The Holistic Care — THC Open Mindfulness API Domain Security
  slug: theholisticcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: theholisticcare
tags:
- Mindfulness
- Education
- Health
- OpenAPI
- Public APIs
- Free
website: https://api.theholisticcare.com/
---
