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
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Mr CTO Agentic Access
  operation_count: 4
  slug: mrcto-ai-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP, stateless) exposing list_categories, search_businesses, get_business and count_businesses over the Plainlist US business dataset; no sign-in on the free tier, paid '
  name: Plainlist MCP Server
  slug: plainlist-mcp
- description: Read-only remote MCP server (Streamable HTTP, no auth) answering questions about the ventures built and held by Mr CTO and Dalessandro & Guarascio and the capabilities the studio offers.
  name: Mr CTO Portfolio MCP Server
  slug: vc-portfolio-mcp
- baseURL: https://data.mrcto.ai
  baseurl_source: declared
  description: The Businesses API from Mr CTO, for businesses.
  name: Mr CTO Businesses API
  slug: mrcto-ai-businesses-api
- baseURL: https://data.mrcto.ai
  baseurl_source: declared
  description: The Categories API from Mr CTO, for categories.
  name: Mr CTO Categories API
  slug: mrcto-ai-categories-api
- baseURL: https://data.mrcto.ai
  baseurl_source: declared
  description: The Count API from Mr CTO, for count.
  name: Mr CTO Count API
  slug: mrcto-ai-count-api
- baseURL: https://data.mrcto.ai
  baseurl_source: declared
  description: The Search API from Mr CTO, for search.
  name: Mr CTO Search API
  slug: mrcto-ai-search-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/mrcto-ai/agentic-access/mrcto-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mrcto-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mrcto-ai/rate-limits/mrcto-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mrcto-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mrcto-ai/plans/mrcto-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mrcto-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mrcto-ai/rules/mrcto-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mrcto-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mrcto-ai/json-ld/mrcto-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mrcto-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mrcto-ai/vocabulary/mrcto-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mrcto-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mrcto-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mrcto-ai/data-model/mrcto-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mrcto-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/mrcto-ai/conventions/mrcto-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mrcto-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/mrcto-ai/errors/mrcto-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mrcto-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mrcto-ai/conformance/mrcto-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mrcto-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mrcto-ai/llms/mrcto-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mrcto-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/mrcto-ai/mcp/mrcto-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mrcto-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mrcto-ai/well-known/mrcto-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mrcto-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mrcto-ai/hosts/mrcto-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mrcto-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mrcto-ai/vendors/mrcto-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mrcto-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mrcto-ai/authentication/mrcto-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mrcto-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mrcto-ai/security/mrcto-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mrcto-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mrcto.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://data.mrcto.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://data.mrcto.ai/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://mrcto.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mrcto.ai/get-started
- group: other
  title: ''
  type: Leadership
  url: https://mrcto.ai/team
- group: start
  title: ''
  type: Login
  url: https://www.mrcto.ai/dashboard
- group: commercial
  title: ''
  type: Pricing
  url: https://lists.mrcto.ai/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mrcto.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mrcto.ai/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mrcto.ai/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://mrcto.ai/transparency
created: '2026-12-24'
description: Mr CTO is a software studio in Grosse Pointe Farms, Michigan, run by Dalessandro & Guarascio LLC, that builds and operates web apps, phone apps, Chrome extensions and data-heavy sites. Its Plainlist product sells US business lists as CSV and exposes a business lookup API (JSON over HTTPS, OpenAPI 3.1) and a remote Streamable HTTP MCP server at data.mrcto.ai for searching businesses by category, state, city or ZIP, with source, licence and directory link on every result. The studio also runs a read-only portfolio MCP server at vc.mrcto.ai.
image: https://mrcto.ai/og?title=Mr+CTO&subtitle=Software+products%2C+built+and+run
json_schemas:
- name: Business
  property_count: 15
  slug: mrcto-ai-business
jsonld:
- class_count: 2
  name: Mrcto Ai Context
  property_count: 17
  slug: mrcto-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at data.mrcto.ai over streamable HTTP; 4 tools listed.
  name: Mr CTO MCP servers
  slug: mr-cto-mcp-servers
modified: '2026-12-24'
name: Mr CTO
nav: Providers
network: true
overview: 'Mr CTO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Businesses API, Categories API, Count API, and 3 more. Tagged areas include Company, Business Data, Business Directory, Local Business, and MCP.


  The Mr CTO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mr CTO''s developer surface includes authentication, documentation, API reference, engineering blog, getting-started guide, pricing, and 24 more developer resources.'
plans:
- name: Mr CTO Plans Pricing
  plan_count: 5
  slug: mrcto-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Mr CTO Rate Limits
  slug: mrcto-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Mr CTO API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: mrcto-ai-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.7
      facet: regulatory
      mean: 13.3
      score: 24.6
      weight: 0.15
    base: 49.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.36
  coverage:
    artifact_dirs: 23
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.3
    developer_ergonomics: 43.6
    discoverability: 76.7
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Mr CTO Authentication
  slug: mrcto-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mr CTO Domain Security
  slug: mrcto-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: find-local-businesses
  slug: mrcto-ai-find-local-businesses
  url: https://artifacts.apis.io/mrcto-ai/skills/mrcto-ai-find-local-businesses.md
- name: size-a-market
  slug: mrcto-ai-size-a-market
  url: https://artifacts.apis.io/mrcto-ai/skills/mrcto-ai-size-a-market.md
slug: mrcto-ai
tags:
- Company
- Business Data
- Business Directory
- Local Business
- MCP
- Open Data
- Lead Lists
- Search
website: https://mrcto.ai/
---
