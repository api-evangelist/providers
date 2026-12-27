---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: GoCodebook Agentic Access
  operation_count: 5
  slug: gocodebook-com-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://gocodebook.com/api
  baseurl_source: declared
  description: The Jurisdictions API from GoCodebook — 2 operation(s) for jurisdictions.
  name: GoCodebook Jurisdictions API
  slug: gocodebook-com-jurisdictions-api
- baseURL: https://gocodebook.com/api
  baseurl_source: declared
  description: The Search API from GoCodebook — 1 operation(s) for search.
  name: GoCodebook Search API
  slug: gocodebook-com-search-api
- baseURL: https://gocodebook.com/api
  baseurl_source: declared
  description: The Topics API from GoCodebook — 1 operation(s) for topics.
  name: GoCodebook Topics API
  slug: gocodebook-com-topics-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/gocodebook-com/capabilities/gocodebook-com-capability-edges.yml
  title: GoCodebook Business Capability Map
  type: CapabilityMap
  url: capabilities/gocodebook-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gocodebook-com/agentic-access/gocodebook-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gocodebook-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/gocodebook-com/plans/gocodebook-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gocodebook-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gocodebook-com/rules/gocodebook-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gocodebook-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gocodebook-com/errors/gocodebook-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gocodebook-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gocodebook-com/conformance/gocodebook-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gocodebook-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gocodebook-com/llms/gocodebook-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gocodebook-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gocodebook-com/mcp/gocodebook-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gocodebook-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gocodebook-com/well-known/gocodebook-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gocodebook-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gocodebook-com/hosts/gocodebook-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gocodebook-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gocodebook-com/vendors/gocodebook-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gocodebook-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gocodebook.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gocodebook.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gocodebook.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://gocodebook.com/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://gocodebook.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gocodebook.com/developers
- group: company
  title: ''
  type: Blog
  url: https://gocodebook.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://gocodebook.com/developers/reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gocodebook
- group: auth
  href: https://artifacts.apis.io/gocodebook-com/authentication/gocodebook-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gocodebook-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gocodebook-com/security/gocodebook-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gocodebook-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gocodebook.com/
created: '2026-11-10'
description: GoCodebook is an AI research assistant that provides searchable access to California building codes, real estate statutes, and local zoning regulations. It offers source‑cited answers for professionals such as architects, engineers, builders, developers, agents, property managers, and attorneys to resolve design, construction, permit, transaction, and tenancy questions.
image: https://assets.gocodebook.com/images/og/page/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at gocodebook.com requiring an API key.
  name: GoCodebook MCP Server
  slug: gocodebook-com-mcp-yml
modified: '2026-11-10'
name: GoCodebook
nav: Providers
network: true
overview: 'GoCodebook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Jurisdictions API, Search API, and Topics API. Tagged areas include Building Codes, Real Estate Law, Zoning, AI Research, and Construction.


  The GoCodebook catalog on APIs.io includes 1 Spectral governance ruleset.


  GoCodebook''s developer surface includes pricing, getting-started guide, documentation, engineering blog, API reference, authentication, and 17 more developer resources.'
plans:
- name: GoCodebook Plans Pricing
  plan_count: 3
  slug: gocodebook-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: GoCodebook API Rules
  rule_count: 37
  severity_counts:
    error: 32
    hint: 0
    info: 4
    warn: 1
  slug: gocodebook-com-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 43.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.2
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 50.9
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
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
screenshot: https://apis.io/screenshots/gocodebook-com/gocodebook-com-2026-12-08T212648.png
security:
- kind: authentication
  name: GoCodebook Authentication
  slug: gocodebook-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GoCodebook Domain Security
  slug: gocodebook-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gocodebook-com
tags:
- Building Codes
- Real Estate Law
- Zoning
- AI Research
- Construction
website: https://gocodebook.com/
---
