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
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 69.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: Api Evangelist Agentic Access
  operation_count: 92
  slug: api-evangelist-agentic-access
  summary_line: 92 operations · 22 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Model Context Protocol server over the same network — concierge tools (get_overview, guide_topic) plus find/get tools for every resource type, served over Streamable HTTP for AI agents.
  name: API Evangelist MCP Server
  slug: api-evangelist-mcp
- description: Individual API resources tracked across the API Evangelist network, drawn from many providers and business sectors and accompanied by OpenAPI reviews.
  name: API Evangelist APIs
  slug: api-evangelist-apis
- description: Over 4,000 stories on the API Evangelist blog since 2010 — the technology, business, and politics of how APIs are changing the way we live and work.
  name: API Evangelist Posts
  slug: api-evangelist-posts
- description: Regular conversations with API producers, consumers, and service providers about how they see APIs and what their biggest challenges are.
  name: API Evangelist Conversations
  slug: api-evangelist-conversations
- description: An alphabetical listing of every company tracked across the API Evangelist network, operating in almost every business sector.
  name: API Evangelist Companies
  slug: api-evangelist-companies
- description: The real-world human experience across teams producing APIs and the consumers who are applying and integrating them as part of business.
  name: API Evangelist Experiences
  slug: api-evangelist-experiences
- description: Modular guidance for teams producing and consuming APIs — snackable real-time guidance for keeping API operations moving forward.
  name: API Evangelist Guidance
  slug: api-evangelist-guidance
- description: The business reasons behind why we govern API operations — aligning the engineering side of operations with the business side of things.
  name: API Evangelist Policies
  slug: api-evangelist-policies
- description: Individual properties of API operations that can be linked to strategy, experience, and policies — and then governed to standardize how things work.
  name: API Evangelist Properties
  slug: api-evangelist-properties
- description: Technical details of API operations that can be automated and enforced, used to align policies with strategy to deliver the desired experience.
  name: API Evangelist Rules
  slug: api-evangelist-rules
- description: The naming and structure of the digital objects we pass back and forth via APIs within the business and personal applications we use.
  name: API Evangelist Schema
  slug: api-evangelist-schema
- description: Common Internet or industry standards used to consistently define API operations and keep the API factory floor well-defined and interoperable.
  name: API Evangelist Standards
  slug: api-evangelist-standards
- description: High-level approaches to shifting the direction of API operations — aligning policies and experiences across the platform.
  name: API Evangelist Strategies
  slug: api-evangelist-strategies
- description: Video content covering API topics, interviews, and walkthroughs of API concepts and technologies.
  name: API Evangelist Videos
  slug: api-evangelist-videos
- description: Organizing the words we use to describe API resources and capabilities — controlled vocabularies that help us get on the same page.
  name: API Evangelist Vocabularies
  slug: api-evangelist-vocabularies
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: GitHub sign-in, API key, and Stripe self-serve billing.
  name: API Evangelist Account API
  slug: api-evangelist-account-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: The 77 focused topic areas and their related-area graph.
  name: API Evangelist Areas API
  slug: api-evangelist-areas-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: The governance building blocks — guidance, rules, policies, standards, strategies, schema, properties, experiences and lifecycle — and the relevance graph between them.
  name: API Evangelist Building Blocks API
  slug: api-evangelist-building-blocks-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: Every way to reach API Evangelist.
  name: API Evangelist Contact API
  slug: api-evangelist-contact-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: Reusability and experience (DX/AX) analysis across a set of APIs.
  name: API Evangelist Discovery API
  slug: api-evangelist-discovery-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: Lint, coverage, waivers, reporting, certification, agent export, pipeline audit, toolsmith, context gate.
  name: API Evangelist Governance API
  slug: api-evangelist-governance-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: Editorial guidance across the history, technology, business, politics, governance, and evangelism of APIs.
  name: API Evangelist Guidance API
  slug: api-evangelist-guidance-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: Demand-side intelligence — what ~5,800 companies (Fortune 1000 + API providers) build, buy, and hire for around APIs, data, and AI. Discovery is free; per-company depth + gaps are Pro. (The supply↔dem
  name: API Evangelist Insights API
  slug: api-evangelist-insights-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: Conversations, videos, white papers, and the newsletter.
  name: API Evangelist Media API
  slug: api-evangelist-media-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: Strategies, experiences, and the stops along the API lifecycle.
  name: API Evangelist Operations API
  slug: api-evangelist-operations-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: Service info and unified search across the whole network.
  name: API Evangelist Overview API
  slug: api-evangelist-overview-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: White papers and reports, and the relevance graph between them.
  name: API Evangelist Papers API
  slug: api-evangelist-papers-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: The API vocabulary and the static machine-readable feeds.
  name: API Evangelist Reference API
  slug: api-evangelist-reference-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: API Evangelist's first-party offerings — the front door to working with Kin Lane.
  name: API Evangelist Services API
  slug: api-evangelist-services-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: The API Evangelist blog — 5,000+ posts since 2010.
  name: API Evangelist Stories API
  slug: api-evangelist-stories-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: 'Curated synthesis over the network rather than raw retrieval: guides assembled for a topic, and the counts behind the catalog.'
  name: API Evangelist Synthesis API
  slug: api-evangelist-synthesis-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: The tag taxonomy across the whole network — the map of everything API Evangelist covers, and the join key behind every /related response.
  name: API Evangelist Tags API
  slug: api-evangelist-tags-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: The API, resource, industry, and people timelines behind sixteen years of research.
  name: API Evangelist Timelines API
  slug: api-evangelist-timelines-api
- baseURL: https://api.apievangelist.com/v1
  baseurl_source: declared
  description: Standards, solutions, tools, schema, and properties — the raw materials of API operations.
  name: API Evangelist Toolbox API
  slug: api-evangelist-toolbox-api
- baseURL: https://mcp.apievangelist.com/mcp
  baseurl_source: declared
  description: Individual API resources tracked across the network, and the relevance graph between them.
  name: API Evangelist APIs API
  slug: api-evangelist-apis-api
artifact_total: 51
collections:
- collection_type: open
  name: API Evangelist Governance & Discovery API
  slug: open-apievangelist-governance
common:
- group: other
  href: https://artifacts.apis.io/api-evangelist/capabilities/api-evangelist-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/api-evangelist-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/api-evangelist/overlays/api-evangelist-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/api-evangelist-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/api-evangelist/overlays/api-evangelist-governance-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/api-evangelist-governance-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/api-evangelist/posts/issues
- group: agent
  href: https://artifacts.apis.io/api-evangelist/agentic-access/api-evangelist-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/api-evangelist-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/api-evangelist/a2a/api-evangelist-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/api-evangelist-a2a.yml
- group: auth
  href: https://artifacts.apis.io/api-evangelist/security/api-evangelist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api-evangelist-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/api-evangelist/authentication/api-evangelist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/api-evangelist-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.apievangelist.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.apievangelist.com
- group: company
  title: ''
  type: Blog
  url: https://apievangelist.com
- group: company
  title: ''
  type: BlogRSS
  url: https://apievangelist.com/atom.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/api-evangelist
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.apievangelist.com/mcp
- group: agent
  title: ''
  type: MCPServerCard
  url: https://apievangelist.com/.well-known/mcp/server-card.json
- group: docs
  title: ''
  type: APIReference
  url: https://developer.apievangelist.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.apievangelist.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://apievangelist.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.apievangelist.com/plans/
- group: start
  title: ''
  type: SignUp
  url: https://api.apievangelist.com/v1/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apievangelist.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apievangelist.com/privacy
- group: agent
  href: https://artifacts.apis.io/api-evangelist/well-known/api-evangelist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/api-evangelist-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://developer.apievangelist.com/.well-known/api-catalog
- group: agent
  href: https://artifacts.apis.io/api-evangelist/llms/api-evangelist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/api-evangelist-llms.txt
- group: agent
  href: https://artifacts.apis.io/api-evangelist/mcp/api-evangelist-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/api-evangelist-mcp.yml
- group: agent
  href: https://artifacts.apis.io/api-evangelist/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/api-evangelist/conventions/api-evangelist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/api-evangelist-conventions.yml
- group: design
  href: https://artifacts.apis.io/api-evangelist/errors/api-evangelist-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/api-evangelist-problem-types.yml
- group: design
  href: https://artifacts.apis.io/api-evangelist/lifecycle/api-evangelist-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/api-evangelist-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/api-evangelist/conformance/api-evangelist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/api-evangelist-conformance.yml
- group: design
  href: https://artifacts.apis.io/api-evangelist/data-model/api-evangelist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/api-evangelist-data-model.yml
- group: design
  href: https://artifacts.apis.io/api-evangelist/rules/api-evangelist-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/api-evangelist-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://vocabularies.apievangelist.com
- group: commercial
  href: https://artifacts.apis.io/api-evangelist/plans/api-evangelist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/api-evangelist-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/api-evangelist/rate-limits/api-evangelist-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/api-evangelist-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/api-evangelist/collections/apievangelist-v1.postman_collection.json
  title: ''
  type: Postman
  url: collections/apievangelist-v1.postman_collection.json
- group: build
  href: https://artifacts.apis.io/api-evangelist/collections/apievangelist-governance.postman_collection.json
  title: ''
  type: Postman
  url: collections/apievangelist-governance.postman_collection.json
- group: build
  href: https://artifacts.apis.io/api-evangelist/collections/apievangelist-governance.opencollection.json
  title: ''
  type: OpenCollection
  url: collections/apievangelist-governance.opencollection.json
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.apievangelist.com/changelog
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.apievangelist.com/deprecation
- group: auth
  title: ''
  type: Security
  url: https://developer.apievangelist.com/security
- group: auth
  title: ''
  type: SecurityTxt
  url: https://developer.apievangelist.com/.well-known/security.txt
- group: operate
  title: ''
  type: RoadMap
  url: https://developer.apievangelist.com/roadmap
created: '2024-10-14'
description: The index of everything available via the API Evangelist developer portal at developer.apievangelist.com — sixteen years of API research served as one REST API, an MCP server for agents, and the static JSON feeds behind each network collection.
finops:
- has_sources: true
  method: derived
  name: Api Evangelist Finops
  primary_unit: subscription
  service_category: ''
  slug: api-evangelist-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/api-evangelist-logos/api-evangelist-butterfly-vertical.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.apievangelist.com over streamable HTTP; 68 tools listed.
  name: API Evangelist MCP Server
  slug: api-evangelist
modified: '2026-08-10'
name: API Evangelist
nav: Providers
network: true
overview: 'API Evangelist publishes 35 API contracts indexed on the [APIs.io](https://apis.io/) network, including Account API, Areas API, Building Blocks API, and 32 more. Tagged areas include API-Evangelist, Developer Portal, API Research, API Governance, and API Discovery.


  The API Evangelist catalog on APIs.io includes 1 Spectral governance ruleset.


  API Evangelist''s developer surface includes authentication, documentation, engineering blog, API reference, getting-started guide, support, pricing, and 37 more developer resources.'
plans:
- name: Api Evangelist Plans Pricing
  plan_count: 4
  slug: api-evangelist-plans-pricing
- name: Api Evangelist Price Estimates
  plan_count: 0
  slug: api-evangelist-price-estimates
random_paper: 33
rate_limits:
- limit_count: 6
  name: Api Evangelist Rate Limits
  slug: api-evangelist-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: API Evangelist API Rules
  rule_count: 47
  severity_counts:
    error: 8
    hint: 0
    info: 8
    warn: 31
  slug: api-evangelist-spectral-rules
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.74
  coverage:
    artifact_dirs: 34
    catalog_earned: 82.0
    catalog_earned_first_party: 24.0
    catalog_gap: 33.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 45.5
    contract_quality: 65.9
    developer_ergonomics: 61.7
    discoverability: 91.7
    operational_transparency: 69.0
  previous_composite: 66.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/api-evangelist/api-evangelist-2026-08-17T080558.png
security:
- kind: authentication
  name: Api Evangelist Authentication
  slug: api-evangelist-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Api Evangelist Domain Security
  slug: api-evangelist-domain-security
  summary_line: TLSv1.3
skill_count: 6
skills:
- name: assemble-a-governance-starter-kit
  slug: api-evangelist-governance-starter-kit
- name: lint-and-score-an-openapi
  slug: api-evangelist-lint-and-score-an-openapi
- name: make-an-api-agent-ready
  slug: api-evangelist-make-an-api-agent-ready
- name: map-the-vendor-landscape
  slug: api-evangelist-map-vendor-landscape
- name: profile-a-companys-api-demand
  slug: api-evangelist-profile-company-demand
- name: research-an-api-topic
  slug: api-evangelist-research-a-topic
slug: api-evangelist
tags:
- API-Evangelist
- Developer Portal
- API Research
- API Governance
- API Discovery
- MCP
- Agents
- API Standards
- API Vocabulary
- A2A
website: https://developer.apievangelist.com
---
