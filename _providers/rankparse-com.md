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
  dimensions:
    agent_card: false
    agent_skills: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: RankParse Agentic Access
  operation_count: 32
  slug: rankparse-com-agentic-access
  summary_line: 32 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.rankparse.com
  baseurl_source: declared
  description: The Account API from RankParse — 1 operation(s) for account.
  name: RankParse Account API
  slug: rankparse-com-account-api
- baseURL: https://api.rankparse.com
  baseurl_source: declared
  description: The Cross-Domain API from RankParse — 4 operation(s) for cross-domain.
  name: RankParse Cross Domain API
  slug: rankparse-com-cross-domain-api
- baseURL: https://api.rankparse.com
  baseurl_source: declared
  description: The Domain Metrics API from RankParse — 3 operation(s) for domain metrics.
  name: RankParse Domain Metrics API
  slug: rankparse-com-domain-metrics-api
- baseURL: https://api.rankparse.com
  baseurl_source: declared
  description: The Link Graph API from RankParse — 5 operation(s) for link graph.
  name: RankParse Link Graph API
  slug: rankparse-com-link-graph-api
- baseURL: https://api.rankparse.com
  baseurl_source: declared
  description: The Page Analysis API from RankParse — 6 operation(s) for page analysis.
  name: RankParse Page Analysis API
  slug: rankparse-com-page-analysis-api
- baseURL: https://api.rankparse.com
  baseurl_source: declared
  description: The Power Endpoints API from RankParse — 3 operation(s) for power endpoints.
  name: RankParse Power Endpoints API
  slug: rankparse-com-power-endpoints-api
- baseURL: https://api.rankparse.com
  baseurl_source: declared
  description: The Rank Tracking API from RankParse — 4 operation(s) for rank tracking.
  name: RankParse Rank Tracking API
  slug: rankparse-com-rank-tracking-api
- baseURL: https://api.rankparse.com
  baseurl_source: declared
  description: The Stubs API from RankParse — 4 operation(s) for stubs.
  name: RankParse Stubs API
  slug: rankparse-com-stubs-api
- baseURL: https://api.rankparse.com
  baseurl_source: declared
  description: The System API from RankParse — 2 operation(s) for system.
  name: RankParse System API
  slug: rankparse-com-system-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/rankparse-com/capabilities/rankparse-com-capability-edges.yml
  title: RankParse Business Capability Map
  type: CapabilityMap
  url: capabilities/rankparse-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rankparse-com/agentic-access/rankparse-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rankparse-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rankparse-com/rate-limits/rankparse-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rankparse-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rankparse-com/plans/rankparse-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rankparse-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rankparse-com/rules/rankparse-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rankparse-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rankparse-com/json-ld/rankparse-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rankparse-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rankparse-com/vocabulary/rankparse-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rankparse-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rankparse-com/data-model/rankparse-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rankparse-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rankparse-com/changelog/rankparse-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rankparse-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/rankparse-com/conventions/rankparse-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rankparse-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rankparse-com/authentication/rankparse-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rankparse-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/rankparse-com/errors/rankparse-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rankparse-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rankparse-com/conformance/rankparse-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rankparse-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rankparse-com/llms/rankparse-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rankparse-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/rankparse-com/mcp/rankparse-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rankparse-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/rankparse-com/hosts/rankparse-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rankparse-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rankparse-com/vendors/rankparse-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rankparse-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/rankparse-com/packages/rankparse-com-packages.yml
  title: ''
  type: Packages
  url: packages/rankparse-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rankparse.com/terms
- group: auth
  title: ''
  type: Security
  url: https://rankparse.com/security
- group: build
  title: ''
  type: SDKs
  url: https://rankparse.com/sdk/node
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rankparse.com/privacy
- group: start
  title: ''
  type: Login
  url: https://rankparse.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rankparse
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rankparse.com/for/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://rankparse.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://rankparse.com/changelog
- group: auth
  href: https://artifacts.apis.io/rankparse-com/security/rankparse-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rankparse-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rankparse-com/security/rankparse-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rankparse-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rankparse.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rankparse.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://rankparse.com/pricing
- group: company
  title: ''
  type: About
  url: https://rankparse.com/about
- group: company
  title: ''
  type: Blog
  url: https://rankparse.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://rankparse.com/roadmap
created: '2026-11-22'
description: 'rankparse-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://rankparse.com/opengraph-image-pwu6ef?2c67acc69b02dba3
json_schemas:
- name: CrawlHistory
  property_count: 6
  slug: rankparse-com-crawl-history
- name: DomainAuthority
  property_count: 8
  slug: rankparse-com-domain-authority
- name: LinkAudit
  property_count: 12
  slug: rankparse-com-link-audit
- name: PagePerformanceData
  property_count: 7
  slug: rankparse-com-page-performance-data
- name: PageSeoData
  property_count: 19
  slug: rankparse-com-page-seo-data
- name: SchemaMarkupEntity
  property_count: 5
  slug: rankparse-com-schema-markup-entity
jsonld:
- class_count: 58
  name: Rankparse Com Context
  property_count: 180
  slug: rankparse-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.rankparse.com requiring an API key.
  name: RankParse MCP Server
  slug: rankparse-com-mcp-yml
modified: '2026-11-22'
name: RankParse
nav: Providers
network: true
overview: 'RankParse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Cross Domain API, Domain Metrics API, and 6 more. Tagged areas include SEO, Artificial Intelligence, Marketing, Tools, and Analytics.


  The RankParse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RankParse''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, pricing, engineering blog, and 28 more developer resources.'
plans:
- name: RankParse Plans Pricing
  plan_count: 4
  slug: rankparse-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 7
  name: RankParse Rate Limits
  slug: rankparse-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: RankParse API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 7
  slug: rankparse-com-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.47
  coverage:
    artifact_dirs: 27
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 58.1
    discoverability: 66.7
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RankParse Authentication
  slug: rankparse-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RankParse Domain Security
  slug: rankparse-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: RankParse Vulnerability Disclosure
  slug: rankparse-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: rankparse-com
tags:
- SEO
- Artificial Intelligence
- Marketing
- Tools
- Analytics
website: https://rankparse.com/
---
