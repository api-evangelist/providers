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
    agent_card: flavored
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Crawlora provides structured web data via a REST API; endpoints require an API key and are documented in the public docs.
  name: Crawlora API
  slug: api
- baseURL: https://api.crawlora.net
  baseurl_source: declared
  description: 'crawlora-net API as documented publicly: 178 operations. Contract generated from the documentation by API Evangelist (2026-10-30); not the provider''s own document.'
  name: crawlora-net API
  slug: crawlora-net-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/crawlora-net/capabilities/crawlora-net-capability-edges.yml
  title: crawlora-net Business Capability Map
  type: CapabilityMap
  url: capabilities/crawlora-net-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/crawlora-net/rate-limits/crawlora-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crawlora-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crawlora-net/plans/crawlora-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crawlora-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crawlora-net/rules/crawlora-net-rules.yml
  title: ''
  type: Spectral
  url: rules/crawlora-net-rules.yml
- group: design
  href: https://artifacts.apis.io/crawlora-net/json-ld/crawlora-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crawlora-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/crawlora-net/vocabulary/crawlora-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crawlora-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/crawlora-net/data-model/crawlora-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crawlora-net-data-model.yml
- group: auth
  href: https://artifacts.apis.io/crawlora-net/security/crawlora-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/crawlora-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crawlora-net/authentication/crawlora-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crawlora-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/crawlora-net/conformance/crawlora-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crawlora-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/crawlora-net/llms/crawlora-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crawlora-net-llms.txt
- group: other
  href: https://artifacts.apis.io/crawlora-net/a2a/crawlora-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/crawlora-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/crawlora-net/mcp/crawlora-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crawlora-net-mcp.yml
- group: auth
  href: https://artifacts.apis.io/crawlora-net/well-known/crawlora-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/crawlora-net-security.txt
- group: agent
  href: https://artifacts.apis.io/crawlora-net/well-known/crawlora-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crawlora-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/crawlora-net/hosts/crawlora-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crawlora-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/crawlora-net/vendors/crawlora-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crawlora-net-vendors.yml
- group: build
  href: https://artifacts.apis.io/crawlora-net/packages/crawlora-net-packages.yml
  title: ''
  type: Packages
  url: packages/crawlora-net-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://crawlora.net/playground
- group: build
  title: ''
  type: SDKs
  url: https://crawlora.net/sdk
- group: operate
  title: ''
  type: ChangeLog
  url: https://crawlora.net/changelog
- group: auth
  href: https://artifacts.apis.io/crawlora-net/security/crawlora-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crawlora-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crawlora-net/security/crawlora-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crawlora-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crawlora.net/
- group: docs
  title: ''
  type: Documentation
  url: https://crawlora.net/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://crawlora.net/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://crawlora.net/contact
- group: company
  title: ''
  type: Blog
  url: https://crawlora.net/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Crawlora-org
- group: commercial
  title: ''
  type: Pricing
  url: https://crawlora.net/pricing
- group: start
  title: ''
  type: Login
  url: https://crawlora.net/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crawlora.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crawlora.net/privacy
- group: commercial
  href: https://artifacts.apis.io/crawlora-net/terms/crawlora-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crawlora-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crawlora-net/privacy/crawlora-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crawlora-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crawlora-net/eligibility/crawlora-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crawlora-net-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crawlora-net/ai-preferences/crawlora-net-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crawlora-net-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crawlora-net/data-license/crawlora-net-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crawlora-net-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crawlora-org/crawlora-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crawlora-org/crawlora-openclaw-skill
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://crawlora.net/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-30'
  detail: API endpoints require an API key; no public OpenAPI spec is provided.
  evidence:
  - status: 401
    url: https://api.crawlora.net/api/v1/amazon/product/B0CHXH39GN?currency=USD&language=en_US
  reason: auth-required
  state: gated
created: '2026-10-30'
description: Crawlora provides web scraping APIs and MCP tools for AI agents, offering over 4,112 endpoints covering search, maps, commerce, finance, and more. Users pay only on successful data retrieval, even for sites that block bots. The platform includes a wide range of datasets, free tools, comprehensive documentation, SDKs, and flexible pricing plans, supporting use cases such as SERP monitoring, property market intelligence, crypto market research, and AI-driven web data workflows.
finops:
- has_sources: true
  method: derived
  name: crawlora-net Finops
  primary_unit: ''
  service_category: ''
  slug: crawlora-net-finops
  template: true
image: https://crawlora.net/favicon.ico
json_schemas:
- name: GetAljazeeraArticleResponse
  property_count: 9
  slug: crawlora-net-get-aljazeera-article-response
- name: GetAppleBooksSearchResponse
  property_count: 19
  slug: crawlora-net-get-apple-books-search-response
- name: GetBenzingaArticleResponse
  property_count: 9
  slug: crawlora-net-get-benzinga-article-response
- name: GetBrisbanetimesArticleResponse
  property_count: 10
  slug: crawlora-net-get-brisbanetimes-article-response
- name: GetBrisbanetimesAuthorResponse
  property_count: 11
  slug: crawlora-net-get-brisbanetimes-author-response
- name: GetCnbcArticleResponse
  property_count: 9
  slug: crawlora-net-get-cnbc-article-response
jsonld:
- class_count: 120
  name: Crawlora Net Context
  property_count: 116
  slug: crawlora-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.crawlora.net requiring an API key.
  name: crawlora-net MCP Server
  slug: crawlora-net-mcp-yml
modified: '2026-10-30'
name: crawlora-net
nav: Providers
network: true
overview: 'crawlora-net is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Scraping, Artificial Intelligence, Data, and MCP.


  The crawlora-net catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  crawlora-net''s developer surface includes authentication, sandbox, changelog, documentation, getting-started guide, support, engineering blog, and 34 more developer resources.'
plans:
- name: crawlora-net Plans Pricing
  plan_count: 5
  slug: crawlora-net-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: crawlora-net Rate Limits
  slug: crawlora-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: crawlora-net API Rules
  rule_count: 12
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 2
  slug: crawlora-net-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 53.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.42
  coverage:
    artifact_dirs: 42
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 59.8
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crawlora-net/crawlora-net-2026-11-03T125548.png
security:
- kind: authentication
  name: crawlora-net Authentication
  slug: crawlora-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: crawlora-net Domain Security
  slug: crawlora-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: crawlora-net Vulnerability Disclosure
  slug: crawlora-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: crawlora-net
tags:
- Company
- Web Scraping
- Artificial Intelligence
- Data
- MCP
website: https://crawlora.net/
---
