---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: GoVisit AI (InHotel) Agentic Access
  operation_count: 25
  slug: govisit-ai-agentic-access
  summary_line: 25 operations · 3 acting
api_count: 1
apis:
- baseURL: https://govisit.ai
  baseurl_source: declared
  description: The Activities API from GoVisit AI (InHotel), for activities.
  name: GoVisit AI (InHotel) Activities API
  slug: govisit-ai-activities-api
- baseURL: https://govisit.ai
  baseurl_source: declared
  description: The Blog API from GoVisit AI (InHotel), for blog.
  name: GoVisit AI (InHotel) Blog API
  slug: govisit-ai-blog-api
- baseURL: https://govisit.ai
  baseurl_source: declared
  description: The Categories API from GoVisit AI (InHotel), for categories.
  name: GoVisit AI (InHotel) Categories API
  slug: govisit-ai-categories-api
- baseURL: https://govisit.ai
  baseurl_source: declared
  description: The Collections API from GoVisit AI (InHotel), for collections.
  name: GoVisit AI (InHotel) Collections API
  slug: govisit-ai-collections-api
- baseURL: https://govisit.ai
  baseurl_source: declared
  description: The Commerce API from GoVisit AI (InHotel), for commerce.
  name: GoVisit AI (InHotel) Commerce API
  slug: govisit-ai-commerce-api
- baseURL: https://govisit.ai
  baseurl_source: declared
  description: The Destinations API from GoVisit AI (InHotel), for destinations.
  name: GoVisit AI (InHotel) Destinations API
  slug: govisit-ai-destinations-api
- baseURL: https://govisit.ai
  baseurl_source: declared
  description: The Documentation API from GoVisit AI (InHotel), for documentation.
  name: GoVisit AI (InHotel) Documentation API
  slug: govisit-ai-documentation-api
- baseURL: https://govisit.ai
  baseurl_source: declared
  description: The Places API from GoVisit AI (InHotel), for places.
  name: GoVisit AI (InHotel) Places API
  slug: govisit-ai-places-api
- baseURL: https://govisit.ai
  baseurl_source: declared
  description: The Statistics API from GoVisit AI (InHotel), for statistics.
  name: GoVisit AI (InHotel) Statistics API
  slug: govisit-ai-statistics-api
- description: Public remote MCP server (Streamable HTTP, no API key) exposing the same read tools and argument schemas as the GoVisit HTTP API, for places, destinations, categories, collections, blog, documentation
  name: GoVisit MCP Server
  slug: govisit-ai-mcp-server
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/govisit-ai/capabilities/govisit-ai-capability-edges.yml
  title: GoVisit AI (InHotel) Business Capability Map
  type: CapabilityMap
  url: capabilities/govisit-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/govisit-ai/data-model/govisit-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/govisit-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/govisit-ai/agentic-access/govisit-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/govisit-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/govisit-ai/rate-limits/govisit-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/govisit-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/govisit-ai/rules/govisit-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/govisit-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/govisit-ai/vocabulary/govisit-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/govisit-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/govisit-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/govisit-ai/errors/govisit-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/govisit-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/govisit-ai/conformance/govisit-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/govisit-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/govisit-ai/llms/govisit-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/govisit-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/govisit-ai/mcp/govisit-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/govisit-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/govisit-ai/well-known/govisit-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/govisit-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/govisit-ai/hosts/govisit-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/govisit-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/govisit-ai/vendors/govisit-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/govisit-ai-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://govisit.ai/en/docs/developers/http-api/reference
- group: auth
  href: https://artifacts.apis.io/govisit-ai/security/govisit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govisit-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://govisit.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://govisit.ai/en/docs/developers/mcp/overview
- group: company
  title: ''
  type: Blog
  url: https://govisit.ai/en/blog
- group: docs
  title: ''
  type: Documentation
  url: https://govisit.ai/en/docs
- group: docs
  title: ''
  type: Documentation
  url: https://govisit.ai/en/docs/developers/agent-skills/overview
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/inhotel-io/govisit-toolkit
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inhotel-io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://govisit.ai/en/docs/general/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://govisit.ai/en/docs/general/privacy-policy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://govisit.ai/.well-known/agent-skills/index.json
created: '2026-11-29'
description: GoVisit AI (InHotel) provides AI-powered discovery and recommendation services for hospitality businesses, enabling hotels, destinations, and travel services to be found, trusted, and booked by guests and AI agents. Operating under inHotel Sàrl in Geneva, Switzerland, the platform offers tools for content management, multilingual AI assistance, and integration with booking systems, helping businesses increase visibility without rebuilding websites.
image: https://govisit.ai/images/landing/travel/traveler-agent-editorial-simple.webp
json_schemas:
- name: author
  property_count: 0
  slug: govisit-ai-author
- name: block0
  property_count: 0
  slug: govisit-ai-block0
- name: block1
  property_count: 0
  slug: govisit-ai-block1
- name: block2
  property_count: 0
  slug: govisit-ai-block2
- name: block3
  property_count: 0
  slug: govisit-ai-block3
- name: block4
  property_count: 0
  slug: govisit-ai-block4
layout: provider
mcp_servers:
- description: Remote MCP server at govisit.ai; 26 tools listed.
  name: GoVisit MCP server
  slug: govisit-mcp-server
modified: '2026-12-03'
name: GoVisit AI (InHotel)
nav: Providers
network: true
overview: 'GoVisit AI (InHotel) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Activities API, Blog API, Categories API, and 7 more. Tagged areas include Hospitality, Travel, AI Discovery, MCP, and Agent Skills.


  The GoVisit AI (InHotel) catalog on APIs.io includes 1 Spectral governance ruleset.


  GoVisit AI (InHotel)''s developer surface includes API reference, documentation, engineering blog, and 23 more developer resources.'
random_paper: 20
rate_limits:
- limit_count: 2
  name: GoVisit AI (InHotel) Rate Limits
  slug: govisit-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: GoVisit AI (InHotel) API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: govisit-ai-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.07
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 63.5
    developer_ergonomics: 20.3
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/govisit-ai/govisit-ai-2026-12-08T213009.png
security:
- kind: domain-security
  name: GoVisit AI (InHotel) Domain Security
  slug: govisit-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: govisit-ai-collection-workflow
  slug: govisit-ai-collection-workflow
  url: https://artifacts.apis.io/govisit-ai/skills/govisit-ai-collection-workflow.md
- name: govisit-ai-get-category-data
  slug: govisit-ai-get-category-data
  url: https://artifacts.apis.io/govisit-ai/skills/govisit-ai-get-category-data.md
- name: govisit-ai-search-and-overview
  slug: govisit-ai-search-and-overview
  url: https://artifacts.apis.io/govisit-ai/skills/govisit-ai-search-and-overview.md
- name: govisit-ai-search-documentation-read-page-faq
  slug: govisit-ai-search-documentation-read-page-faq
  url: https://artifacts.apis.io/govisit-ai/skills/govisit-ai-search-documentation-read-page-faq.md
slug: govisit-ai
tags:
- Hospitality
- Travel
- AI Discovery
- MCP
- Agent Skills
- Places
website: https://govisit.ai/
---
