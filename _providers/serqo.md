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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Serqo Agentic Access
  operation_count: 11
  slug: serqo-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.serqo.io
  baseurl_source: declared
  description: 'Structured Google and Bing search results over one REST API: web, image, news and video search, Google autocomplete and keyword expansion, Google Trends trending topics, supported-engine metadata, and'
  name: Serqo Search API
  slug: serqo-api
artifact_total: 20
common:
- group: operate
  href: https://artifacts.apis.io/serqo/rate-limits/serqo-account-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/serqo-account-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/serqo/overlays/serqo-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/serqo-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/serqo/agentic-access/serqo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/serqo-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/serqo/rate-limits/serqo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/serqo-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/serqo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/serqo/conventions/serqo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/serqo-conventions.yml
- group: design
  href: https://artifacts.apis.io/serqo/lifecycle/serqo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/serqo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/serqo/errors/serqo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/serqo-problem-types.yml
- group: build
  href: https://artifacts.apis.io/serqo/mcp/serqo-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/serqo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/serqo/mcp/serqo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/serqo-mcp.yml
- group: build
  href: https://artifacts.apis.io/serqo/integrations/serqo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/serqo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/serqo/capabilities/serqo-capability-edges.yml
  title: Serqo Business Capability Map
  type: X-CapabilityMap
  url: capabilities/serqo-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/serqo/plans/serqo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/serqo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/serqo/rules/serqo-rules.yml
  title: ''
  type: Spectral
  url: rules/serqo-rules.yml
- group: design
  href: https://artifacts.apis.io/serqo/json-ld/serqo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/serqo-context.jsonld
- group: design
  href: https://artifacts.apis.io/serqo/vocabulary/serqo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/serqo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/serqo/data-model/serqo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/serqo-data-model.yml
- group: design
  href: https://artifacts.apis.io/serqo/conventions/serqo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/serqo-conventions.yml
- group: auth
  href: https://artifacts.apis.io/serqo/authentication/serqo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/serqo-authentication.yml
- group: design
  href: https://artifacts.apis.io/serqo/conformance/serqo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/serqo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/serqo/llms/serqo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serqo-llms.txt
- group: other
  href: https://artifacts.apis.io/serqo/hosts/serqo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/serqo-hosts.yml
- group: build
  href: https://artifacts.apis.io/serqo/packages/serqo-packages.yml
  title: ''
  type: SDKs
  url: packages/serqo-packages.yml
- group: build
  href: https://artifacts.apis.io/serqo/packages/serqo-packages.yml
  title: ''
  type: Packages
  url: packages/serqo-packages.yml
- group: start
  title: ''
  type: Login
  url: https://serqo.io/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/serqo-io
- group: auth
  href: https://artifacts.apis.io/serqo/security/serqo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serqo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://serqo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://serqo.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://serqo.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://serqo.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://serqo.io/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://serqo.io/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://serqo.io/docs/quickstart
- group: other
  title: ''
  type: Playground
  url: https://serqo.io/console/playground
- group: start
  title: ''
  type: SignUp
  url: https://serqo.io/signin?mode=signup&next=%2Fconsole%2Fplayground
- group: operate
  title: ''
  type: Support
  url: https://serqo.io/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://serqo.io/status
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://serqo.io/privacy
- group: other
  title: ''
  type: APIsJSON
  url: https://serqo.io/apis.json
created: '2026-11-24'
description: Serqo is a search results API that returns structured Google and Bing results for web, image, news and video searches from one endpoint. It also offers Google autocomplete with multi-step keyword expansion, Google Trends trending topics, and an account endpoint that reports plan, credits and limits. Requests use an x-api-key header, and failed requests are not charged. Serqo publishes its own OpenAPI 3.1 contract, official SDKs for six languages and a local MCP server. Accounts start with one-time free credits; paid monthly plans and one-time credit packs are self-serve.
image: https://serqo.io/assets/social-card.png
json_schemas:
- name: AutocompleteRequest
  property_count: 12
  slug: serqo-autocomplete-request
- name: MeSuccess
  property_count: 3
  slug: serqo-me-success
- name: PostV1SearchRequest
  property_count: 5
  slug: serqo-post-v1-search-request
- name: PostV1SearchResponse
  property_count: 3
  slug: serqo-post-v1-search-response
- name: SearchRequest
  property_count: 14
  slug: serqo-search-request
- name: SearchSuccess
  property_count: 4
  slug: serqo-search-success
- name: TrendsRequest
  property_count: 14
  slug: serqo-trends-request
jsonld:
- class_count: 19
  name: Serqo Context
  property_count: 90
  slug: serqo-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 4 tools listed.
  name: Serqo MCP Server
  slug: serqo-mcp-server
modified: '2026-12-25'
name: Serqo
nav: Providers
network: true
overview: 'Serqo publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Search API. Tagged areas include Search, SERP, Google, Bing, and Autocomplete.


  The Serqo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Serqo''s developer surface includes authentication, documentation, pricing, API reference, getting-started guide, signup flow, support, and 33 more developer resources.'
plans:
- name: Serqo Plans Pricing
  plan_count: 10
  slug: serqo-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Serqo Account Rate Limits
  slug: serqo-account-rate-limits
- limit_count: 5
  name: Serqo Rate Limits
  slug: serqo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Serqo API Rules
  rule_count: 64
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 6
  slug: serqo-rules
score:
  band: strong
  composite: 65.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 61.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.83
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 27.8
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.8
    developer_ergonomics: 65.1
    discoverability: 78.3
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.0
  provenance:
    agentic_access: derived
    conformance: derived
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
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Serqo Authentication
  slug: serqo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Serqo Domain Security
  slug: serqo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: serqo-keyword-expansion
  slug: serqo-keyword-expansion
  url: https://artifacts.apis.io/serqo/skills/serqo-keyword-expansion.md
- name: serqo-search
  slug: serqo-search
  url: https://artifacts.apis.io/serqo/skills/serqo-search.md
- name: serqo-trending-topics
  slug: serqo-trending-topics
  url: https://artifacts.apis.io/serqo/skills/serqo-trending-topics.md
slug: serqo
tags:
- Search
- SERP
- Google
- Bing
- Autocomplete
- Trends
- SEO
- AI Agents
website: https://serqo.io/
---
