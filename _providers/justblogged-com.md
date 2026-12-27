---
access_model:
  confidence: medium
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: JustBlogged Agentic Access
  operation_count: 45
  slug: justblogged-com-agentic-access
  summary_line: 45 operations · 27 acting
api_count: 1
apis:
- baseURL: https://justblogged.com/api
  baseurl_source: declared
  description: Blog-scoped API key management
  name: JustBlogged API Keys API
  slug: justblogged-com-api-keys-api
- baseURL: https://justblogged.com/api
  baseurl_source: declared
  description: Blog discovery and selection
  name: JustBlogged Blogs API
  slug: justblogged-com-blogs-api
- baseURL: https://justblogged.com/api
  baseurl_source: declared
  description: Collection (category) management
  name: JustBlogged Collections API
  slug: justblogged-com-collections-api
- baseURL: https://justblogged.com/api
  baseurl_source: declared
  description: Blog image uploads
  name: JustBlogged Images API
  slug: justblogged-com-images-api
- baseURL: https://justblogged.com/api
  baseurl_source: declared
  description: Blog member discovery
  name: JustBlogged Members API
  slug: justblogged-com-members-api
- baseURL: https://justblogged.com/api
  baseurl_source: declared
  description: Static page management
  name: JustBlogged Pages API
  slug: justblogged-com-pages-api
- baseURL: https://justblogged.com/api
  baseurl_source: declared
  description: Blog post management
  name: JustBlogged Posts API
  slug: justblogged-com-posts-api
- baseURL: https://justblogged.com/api
  baseurl_source: declared
  description: Blog redirect management
  name: JustBlogged Redirects API
  slug: justblogged-com-redirects-api
- baseURL: https://justblogged.com/api
  baseurl_source: declared
  description: Tag management
  name: JustBlogged Tags API
  slug: justblogged-com-tags-api
- baseURL: https://justblogged.com/api
  baseurl_source: declared
  description: The Themes API from JustBlogged — 5 operation(s) for themes.
  name: JustBlogged Themes API
  slug: justblogged-com-themes-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/justblogged-com/capabilities/justblogged-com-capability-edges.yml
  title: JustBlogged Business Capability Map
  type: CapabilityMap
  url: capabilities/justblogged-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/justblogged-com/agentic-access/justblogged-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/justblogged-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/justblogged-com/plans/justblogged-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/justblogged-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/justblogged-com/rules/justblogged-com-rules.yml
  title: ''
  type: Spectral
  url: rules/justblogged-com-rules.yml
- group: design
  href: https://artifacts.apis.io/justblogged-com/json-ld/justblogged-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/justblogged-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/justblogged-com/vocabulary/justblogged-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/justblogged-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/justblogged-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/justblogged-com/data-model/justblogged-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/justblogged-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/justblogged-com/errors/justblogged-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/justblogged-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/justblogged-com/conformance/justblogged-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/justblogged-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/justblogged-com/llms/justblogged-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/justblogged-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/justblogged-com/mcp/justblogged-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/justblogged-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/justblogged-com/well-known/justblogged-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/justblogged-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/justblogged-com/hosts/justblogged-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/justblogged-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/justblogged-com/vendors/justblogged-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/justblogged-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://justblogged.com/help
- group: start
  title: ''
  type: Login
  url: https://justblogged.com/auth/login
- group: auth
  href: https://artifacts.apis.io/justblogged-com/authentication/justblogged-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/justblogged-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/justblogged-com/security/justblogged-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justblogged-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://justblogged.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://justblogged.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://justblogged.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://justblogged.com/openapi.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://justblogged.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://justblogged.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://justblogged.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://justblogged.com/terms
created: '2026-11-13'
description: JustBlogged offers a free blogging platform that lets users publish on custom domains with built‑in themes, SEO tools, and collaborative features. It targets writers who want a simple, hosted solution without the hassle of managing plugins or server infrastructure, providing both free and paid Pro plans for enhanced capabilities.
image: https://justblogged.com/og-image.jpg
json_schemas:
- name: CreateCollectionRequest
  property_count: 3
  slug: justblogged-com-create-collection-request
- name: CreatePageRequest
  property_count: 6
  slug: justblogged-com-create-page-request
- name: CreatePostRequest
  property_count: 10
  slug: justblogged-com-create-post-request
- name: Post
  property_count: 15
  slug: justblogged-com-post
- name: UpdatePageRequest
  property_count: 6
  slug: justblogged-com-update-page-request
- name: UpdatePostRequest
  property_count: 10
  slug: justblogged-com-update-post-request
jsonld:
- class_count: 38
  name: Justblogged Com Context
  property_count: 67
  slug: justblogged-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at justblogged.com.
  name: JustBlogged MCP Server
  slug: justblogged-com-mcp-yml
modified: '2026-11-13'
name: JustBlogged
nav: Providers
network: true
overview: 'JustBlogged publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including API Keys API, Blogs API, Collections API, and 7 more. Tagged areas include Blogging, Platform, Free, Custom-Domain, and Software-as-a-Service.


  The JustBlogged catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JustBlogged''s developer surface includes support, authentication, documentation, API reference, pricing, engineering blog, and 21 more developer resources.'
plans:
- name: JustBlogged Plans Pricing
  plan_count: 2
  slug: justblogged-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: JustBlogged API Rules
  rule_count: 62
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 8
  slug: justblogged-com-rules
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
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.8
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/justblogged-com/justblogged-com-2026-12-08T222215.png
security:
- kind: authentication
  name: JustBlogged Authentication
  slug: justblogged-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: JustBlogged Domain Security
  slug: justblogged-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: justblogged-com-create-and-manage-blog
  slug: justblogged-com-create-and-manage-blog
  url: https://artifacts.apis.io/justblogged-com/skills/justblogged-com-create-and-manage-blog.md
- name: justblogged-com-manage-post
  slug: justblogged-com-manage-post
  url: https://artifacts.apis.io/justblogged-com/skills/justblogged-com-manage-post.md
- name: justblogged-com-manage-tags
  slug: justblogged-com-manage-tags
  url: https://artifacts.apis.io/justblogged-com/skills/justblogged-com-manage-tags.md
- name: justblogged-com-pages-crud
  slug: justblogged-com-pages-crud
  url: https://artifacts.apis.io/justblogged-com/skills/justblogged-com-pages-crud.md
slug: justblogged-com
tags:
- Blogging
- Platform
- Free
- Custom-Domain
- Software-as-a-Service
website: https://justblogged.com/
---
