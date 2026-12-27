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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CatchDoms Expired Domains API Agentic Access
  operation_count: 5
  slug: catchdoms-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://catchdoms.com/api
  baseurl_source: declared
  description: The Domains API from CatchDoms Expired Domains API — 2 operation(s) for domains.
  name: CatchDoms Expired Domains API Domains API
  phrasing_intents:
  - id: listDomains
    intent: Search expired and auction domains
    question: What expired domains have a quality score above 70 in a given TLD?
  - id: getDomain
    intent: Get full details for one domain
    question: What are the quality score and traffic estimate for a specific domain?
  phrasing_ops: 2
  slug: catchdoms-domains-api
- baseURL: https://catchdoms.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Free API from CatchDoms Expired Domains API — 1 operation(s) for free.
  name: CatchDoms Expired Domains API Free API
  phrasing_intents:
  - id: freeDomains
    intent: Search free domains (demo)
    question: Can I search expired domains without logging in?
  phrasing_ops: 1
  slug: catchdoms-free-api
- baseURL: https://catchdoms.com/api
  baseurl_source: declared
  description: The Pending-Delete API from CatchDoms Expired Domains API — 2 operation(s) for pending-delete.
  name: CatchDoms Expired Domains API Pending Delete API
  phrasing_intents:
  - id: listPendingDeleteDomains
    intent: List domains about to drop
    question: Which domains are scheduled to drop this week?
  - id: getPendingDeleteDomain
    intent: Look up one pending-delete domain
    question: What is the estimated drop date of a specific domain?
  phrasing_ops: 2
  slug: catchdoms-pending-delete-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/catchdoms/agentic-access/catchdoms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/catchdoms-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/catchdoms/plans/catchdoms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/catchdoms-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/catchdoms/rules/catchdoms-rules.yml
  title: ''
  type: Spectral
  url: rules/catchdoms-rules.yml
- group: design
  href: https://artifacts.apis.io/catchdoms/json-ld/catchdoms-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/catchdoms-context.jsonld
- group: design
  href: https://artifacts.apis.io/catchdoms/vocabulary/catchdoms-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/catchdoms-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/catchdoms/data-model/catchdoms-data-model.yml
  title: ''
  type: DataModel
  url: data-model/catchdoms-data-model.yml
- group: operate
  href: https://artifacts.apis.io/catchdoms/changelog/catchdoms-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/catchdoms-changelog.yml
- group: design
  href: https://artifacts.apis.io/catchdoms/errors/catchdoms-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/catchdoms-problem-types.yml
- group: design
  href: https://artifacts.apis.io/catchdoms/conformance/catchdoms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/catchdoms-conformance.yml
- group: other
  href: https://artifacts.apis.io/catchdoms/overlays/catchdoms-openapi-overlay.yml
  title: ''
  type: Overlay
  url: overlays/catchdoms-openapi-overlay.yml
- group: agent
  href: https://artifacts.apis.io/catchdoms/llms/catchdoms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/catchdoms-llms.txt
- group: agent
  href: https://artifacts.apis.io/catchdoms/mcp/catchdoms-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/catchdoms-mcp.yml
- group: agent
  href: https://artifacts.apis.io/catchdoms/well-known/catchdoms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/catchdoms-well-known.yml
- group: other
  href: https://artifacts.apis.io/catchdoms/hosts/catchdoms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/catchdoms-hosts.yml
- group: other
  href: https://artifacts.apis.io/catchdoms/vendors/catchdoms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/catchdoms-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://catchdoms.com/tlds/help
- group: start
  title: ''
  type: SignUp
  url: https://catchdoms.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://catchdoms.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://catchdoms.com/tlds/news
- group: other
  title: ''
  type: Leadership
  url: https://catchdoms.com/tlds/team
- group: auth
  href: https://artifacts.apis.io/catchdoms/authentication/catchdoms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/catchdoms-authentication.yml
- group: auth
  href: https://artifacts.apis.io/catchdoms/security/catchdoms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/catchdoms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://catchdoms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://catchdoms.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://catchdoms.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://catchdoms.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://catchdoms.com/terms
- group: company
  title: ''
  type: Blog
  url: https://catchdoms.com/blog
created: '2026-09-27'
description: CatchDoms provides an API to discover expired and expiring domain names across multiple registrars such as Dynadot, GoDaddy, Catched, and DropCatch. Users can filter results by domain age, backlink count, domain authority, and other SEO metrics. The service also assigns a quality score to help identify hidden gem domains for resale or branding. Documentation includes endpoints for searching, retrieving domain details, and accessing historical data, supporting JSON responses and pagination. The platform aims to empower marketers, investors, and developers to capitalize on the secondary domain market efficiently.
finops:
- has_sources: true
  method: derived
  name: CatchDoms Expired Domains API Finops
  primary_unit: subscription
  service_category: ''
  slug: catchdoms-finops
  template: false
image: https://catchdoms.com/images/og.jpg
json_schemas:
- name: Domain
  property_count: 57
  slug: catchdoms-domain
- name: FreeDomain
  property_count: 16
  slug: catchdoms-free-domain
- name: PaginationLinks
  property_count: 4
  slug: catchdoms-pagination-links
- name: PaginationMeta
  property_count: 6
  slug: catchdoms-pagination-meta
- name: PendingDeleteDomain
  property_count: 23
  slug: catchdoms-pending-delete-domain
jsonld:
- class_count: 5
  name: Catchdoms Context
  property_count: 74
  slug: catchdoms-context
layout: provider
mcp_servers:
- description: Remote MCP server at catchdoms.com.
  name: CatchDoms Expired Domains API MCP Server
  slug: catchdoms-mcp-yml
modified: '2026-09-27'
name: CatchDoms Expired Domains API
nav: Providers
network: true
overview: 'CatchDoms Expired Domains API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Domains API, Free API, and Pending Delete API. Tagged areas include Company, Domains, SEO, and Expired.


  The CatchDoms Expired Domains API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CatchDoms Expired Domains API''s developer surface includes changelog, support, signup flow, authentication, documentation, API reference, pricing, and 21 more developer resources.'
plans:
- name: CatchDoms Expired Domains API Plans Pricing
  plan_count: 5
  slug: catchdoms-plans-pricing
- name: CatchDoms Expired Domains API Price Estimates
  plan_count: 0
  slug: catchdoms-price-estimates
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: CatchDoms Expired Domains API API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: catchdoms-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 52.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.43
  coverage:
    artifact_dirs: 30
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 34.9
    discoverability: 80.0
    operational_transparency: 14.3
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/catchdoms/catchdoms-2026-10-11T102804.png
security:
- kind: authentication
  name: CatchDoms Expired Domains API Authentication
  slug: catchdoms-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CatchDoms Expired Domains API Domain Security
  slug: catchdoms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: catchdoms
tags:
- Company
- Domains
- SEO
- Expired
website: https://catchdoms.com/
---
