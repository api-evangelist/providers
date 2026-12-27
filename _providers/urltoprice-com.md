---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: URL to Price Agentic Access
  operation_count: 1
  slug: urltoprice-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Price and stock extraction API for any online store URL.
  name: URL to Price API
  slug: url-to-price-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/urltoprice-com/agentic-access/urltoprice-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/urltoprice-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/urltoprice-com/plans/urltoprice-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/urltoprice-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/urltoprice-com/rules/urltoprice-com-rules.yml
  title: ''
  type: Spectral
  url: rules/urltoprice-com-rules.yml
- group: design
  href: https://artifacts.apis.io/urltoprice-com/vocabulary/urltoprice-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/urltoprice-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/urltoprice-com/conformance/urltoprice-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/urltoprice-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/urltoprice-com/llms/urltoprice-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/urltoprice-com-llms.txt
- group: build
  href: https://artifacts.apis.io/urltoprice-com/mcp/urltoprice-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/urltoprice-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/urltoprice-com/mcp/urltoprice-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/urltoprice-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/urltoprice-com/well-known/urltoprice-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/urltoprice-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/urltoprice-com/hosts/urltoprice-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/urltoprice-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://urltoprice.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://urltoprice.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://urltoprice.com/login
- group: auth
  href: https://artifacts.apis.io/urltoprice-com/security/urltoprice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urltoprice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://urltoprice.com
- group: docs
  title: ''
  type: Documentation
  url: https://urltoprice.com/docs
created: '2026-12-09'
description: URL to Price provides a unified API that extracts product price, stock status, and detailed information from any online store by supplying the product page URL. The service loads pages using real browsers, handling JavaScript-heavy sites, and returns structured JSON including price, currency, availability, title, images, brand, and specifications. It offers free tier usage with 1,000 responses in the first month and supports bulk requests for up to 100 URLs per call, with rate limits of 600 requests per minute. Plans start at $29 per month, and the API is documented at https://urltoprice.com/docs.
layout: provider
mcp_servers:
- description: Remote MCP server at urltoprice.com requiring an API key.
  name: URL to Price MCP Server
  slug: urltoprice-com-mcp-yml
modified: '2026-12-09'
name: URL to Price
nav: Providers
network: true
overview: 'URL to Price is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Price API, Product Data, Stock Availability, and Pricing.


  The URL to Price catalog on APIs.io includes 1 Spectral governance ruleset.


  URL to Price''s developer surface includes support, documentation, and 14 more developer resources.'
plans:
- name: URL to Price Plans Pricing
  plan_count: 3
  slug: urltoprice-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: URL to Price API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: urltoprice-com-rules
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 21.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.37
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.8
    catalog_earned_first_party: 12.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 70.0
    operational_transparency: 0.0
  previous_composite: 21.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: URL to Price Domain Security
  slug: urltoprice-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: urltoprice-com
tags:
- Price API
- Product Data
- Stock Availability
- Pricing
website: https://urltoprice.com
---
