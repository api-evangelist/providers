---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: StackScan Agentic Access
  operation_count: 20
  slug: stackscan-com-agentic-access
  summary_line: 20 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.stackscan.com
  baseurl_source: declared
  description: Technology lookup, company enrichment, technology history and eCommerce list API; bearer token plus X-Tenant-Id workspace header, credit-metered.
  name: StackScan API
  slug: stackscan-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/stackscan-com/agentic-access/stackscan-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stackscan-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/stackscan-com/rate-limits/stackscan-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stackscan-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stackscan-com/plans/stackscan-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stackscan-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stackscan-com/rules/stackscan-com-rules.yml
  title: ''
  type: Spectral
  url: rules/stackscan-com-rules.yml
- group: design
  href: https://artifacts.apis.io/stackscan-com/json-ld/stackscan-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stackscan-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/stackscan-com/vocabulary/stackscan-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stackscan-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stackscan-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stackscan-com/data-model/stackscan-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stackscan-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/stackscan-com/conventions/stackscan-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stackscan-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/stackscan-com/errors/stackscan-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/stackscan-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/stackscan-com/errors/stackscan-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stackscan-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stackscan-com/conformance/stackscan-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stackscan-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stackscan-com/llms/stackscan-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stackscan-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/stackscan-com/mcp/stackscan-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stackscan-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stackscan-com/well-known/stackscan-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stackscan-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stackscan-com/hosts/stackscan-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stackscan-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stackscan-com/vendors/stackscan-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stackscan-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/stackscan-com/packages/stackscan-com-packages.yml
  title: ''
  type: SDKs
  url: packages/stackscan-com-packages.yml
- group: build
  href: https://artifacts.apis.io/stackscan-com/packages/stackscan-com-packages.yml
  title: ''
  type: Packages
  url: packages/stackscan-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.stackscan.com/docs/api
- group: auth
  href: https://artifacts.apis.io/stackscan-com/authentication/stackscan-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stackscan-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stackscan-com/security/stackscan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackscan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stackscan.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.stackscan.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.stackscan.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.stackscan.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stackscan.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.stackscan.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stackscan.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stackscan.com/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://app.stackscan.com/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stackscan
created: '2026-11-27'
description: 'StackScan is a technology and company intelligence service: it identifies what any website is built with, what it used before, and who is behind it, and builds lead lists of sites by technology, keyword or eCommerce products from an index of hundreds of millions of sites. Its REST API offers domain, technology and company lookups, batch enrichment, technology history and eCommerce store and product lists, with a local MCP server.'
image: https://www.stackscan.com/assets/images/og-card-2026-11d.jpg
json_schemas:
- name: CompanyBatchLookupRequest
  property_count: 1
  slug: stackscan-com-company-batch-lookup-request
- name: DomainTechBatchLookupRequest
  property_count: 4
  slug: stackscan-com-domain-tech-batch-lookup-request
- name: TechLookupListRequest
  property_count: 9
  slug: stackscan-com-tech-lookup-list-request
jsonld:
- class_count: 3
  name: Stackscan Com Context
  property_count: 13
  slug: stackscan-com-context
layout: provider
mcp_servers:
- description: Local MCP server wrapping the StackScan API endpoints as tools for MCP clients (MIT licensed).
  name: StackScan MCP Server
  slug: stackscan-mcp-server
modified: '2026-11-27'
name: StackScan
nav: Providers
network: true
overview: 'StackScan publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technographics, Lead Generation, Data Enrichment, and E-Commerce.


  The StackScan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StackScan''s developer surface includes getting-started guide, authentication, documentation, API reference, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: StackScan Plans Pricing
  plan_count: 3
  slug: stackscan-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: StackScan Rate Limits
  slug: stackscan-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: StackScan API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: stackscan-com-rules
score:
  band: strong
  composite: 56.4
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
    base: 56.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.36
  coverage:
    artifact_dirs: 25
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 50.6
    discoverability: 71.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: StackScan Authentication
  slug: stackscan-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: StackScan Domain Security
  slug: stackscan-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: stackscan-enrich-domains
  slug: stackscan-com-enrich-domains
  url: https://artifacts.apis.io/stackscan-com/skills/stackscan-com-enrich-domains.md
slug: stackscan-com
tags:
- Company
- Technographics
- Lead Generation
- Data Enrichment
- E-Commerce
- Sales Intelligence
website: https://www.stackscan.com/
---
