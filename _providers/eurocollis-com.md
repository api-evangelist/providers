---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: EuroCollis Agentic Access
  operation_count: 4
  slug: eurocollis-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Read-only logistics data for supported Europe ↔ Africa shipping routes. Bookings are completed on https://www.eurocollis.com.
  name: EuroCollis Public API
  slug: eurocollis-public-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/eurocollis-com/agentic-access/eurocollis-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eurocollis-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/eurocollis-com/rules/eurocollis-com-rules.yml
  title: ''
  type: Spectral
  url: rules/eurocollis-com-rules.yml
- group: design
  href: https://artifacts.apis.io/eurocollis-com/json-ld/eurocollis-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eurocollis-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/eurocollis-com/vocabulary/eurocollis-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eurocollis-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/eurocollis-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eurocollis-com/data-model/eurocollis-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eurocollis-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/eurocollis-com/authentication/eurocollis-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eurocollis-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/eurocollis-com/conformance/eurocollis-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eurocollis-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eurocollis-com/llms/eurocollis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eurocollis-com-llms.txt
- group: build
  href: https://artifacts.apis.io/eurocollis-com/mcp/eurocollis-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/eurocollis-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/eurocollis-com/mcp/eurocollis-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eurocollis-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/eurocollis-com/hosts/eurocollis-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eurocollis-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/eurocollis-com/vendors/eurocollis-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eurocollis-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eurocollis-com/security/eurocollis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eurocollis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eurocollis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.eurocollis.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.eurocollis.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.eurocollis.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.eurocollis.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.eurocollis.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.eurocollis.com/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eurocollis.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eurocollis.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eurocollis.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.eurocollis.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.eurocollis.com/login
- group: build
  title: ''
  type: Postman
  url: https://www.eurocollis.com/postman
created: '2026-11-07'
description: EuroCollis is a transport marketplace and courier operating platform connecting Europe and Africa. Senders can compare and book verified independent couriers, while couriers can publish trips, manage shipments and grow their reach. The platform offers route availability details, pricing, and tools for managing transport businesses, aiming to streamline logistics between the two continents.
image: https://www.eurocollis.com/og-image.jpg
jsonld:
- class_count: 4
  name: Eurocollis Com Context
  property_count: 17
  slug: eurocollis-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.eurocollis.com requiring an API key.
  name: EuroCollis MCP Server
  slug: eurocollis-com-mcp-yml
modified: '2026-11-07'
name: EuroCollis
nav: Providers
network: true
overview: 'EuroCollis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Transport, Marketplace, Europe, and Africa.


  The EuroCollis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EuroCollis'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 20 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: EuroCollis API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: eurocollis-com-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 24.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.94
  coverage:
    artifact_dirs: 28
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 18.1
    contract_governance: 22.0
    contract_quality: 12.7
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 2.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EuroCollis Authentication
  slug: eurocollis-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EuroCollis Domain Security
  slug: eurocollis-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eurocollis-com
tags:
- Logistics
- Transport
- Marketplace
- Europe
- Africa
- Couriers
website: https://eurocollis.com/
---
