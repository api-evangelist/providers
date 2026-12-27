---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - rate-limits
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PaintDial Agentic Access
  operation_count: 1
  slug: paintdial-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://www.paintdial.co.uk/mcp
  baseurl_source: declared
  description: 'Free, read-only Model Context Protocol endpoint (JSON-RPC 2.0 over Streamable HTTP, POST only, stateless) with two tools, find_closest_paints and get_paint, that find the closest UK paints to a named '
  name: PaintDial MCP Connector
  slug: paintdial-mcp
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/paintdial/capabilities/paintdial-capability-edges.yml
  title: PaintDial Business Capability Map
  type: CapabilityMap
  url: capabilities/paintdial-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/paintdial/agentic-access/paintdial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paintdial-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/paintdial/rate-limits/paintdial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paintdial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paintdial/plans/paintdial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paintdial-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/paintdial/rules/paintdial-rules.yml
  title: ''
  type: Spectral
  url: rules/paintdial-rules.yml
- group: design
  href: https://artifacts.apis.io/paintdial/conventions/paintdial-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paintdial-conventions.yml
- group: design
  href: https://artifacts.apis.io/paintdial/errors/paintdial-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paintdial-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paintdial/conformance/paintdial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paintdial-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paintdial/llms/paintdial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paintdial-llms.txt
- group: build
  href: https://artifacts.apis.io/paintdial/mcp/paintdial-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/paintdial-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/paintdial/hosts/paintdial-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paintdial-hosts.yml
- group: other
  href: https://artifacts.apis.io/paintdial/vendors/paintdial-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paintdial-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.paintdial.co.uk/press/
- group: auth
  href: https://artifacts.apis.io/paintdial/security/paintdial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paintdial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paintdial.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://www.paintdial.co.uk/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.paintdial.co.uk/developers/
- group: operate
  title: ''
  type: Support
  url: https://www.paintdial.co.uk/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paintdial.co.uk/privacy/
- group: company
  title: ''
  type: About
  url: https://www.paintdial.co.uk/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paintdial.co.uk/developers/
created: '2026-12-03'
description: PaintDial is a free, independent UK website, built by Will Phillips, for finding paint colours across brands. It matches a photo, a known paint, a hex value, a RAL Classic, BS 4800 or Dulux Trade code to the closest colours in the ranges of brands sold in the UK, ranked by measured colour difference. For AI assistants it runs a free, read-only Model Context Protocol connector at https://www.paintdial.co.uk/mcp (no sign-in, no key, 20 requests a minute per address) that finds the closest paints to a named colour or hex value and looks up a single paint, described by a published OpenAPI document and an MCP registry server.json.
image: https://www.paintdial.co.uk/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at www.paintdial.co.uk over streamable HTTP; 2 tools listed.
  name: PaintDial MCP server
  slug: paintdial-mcp-server
modified: '2026-12-03'
name: PaintDial
nav: Providers
network: true
overview: 'PaintDial publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: MCP Connector. Tagged areas include Paint, Colour Matching, Home Improvement, Interior Design, and MCP.


  The PaintDial catalog on APIs.io includes 1 Spectral governance ruleset.


  PaintDial''s developer surface includes documentation, getting-started guide, support, pricing, and 17 more developer resources.'
plans:
- name: PaintDial Plans Pricing
  plan_count: 1
  slug: paintdial-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: PaintDial Rate Limits
  slug: paintdial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: PaintDial API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: paintdial-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.19
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 25.6
    discoverability: 76.7
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PaintDial Domain Security
  slug: paintdial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paintdial
tags:
- Paint
- Colour Matching
- Home Improvement
- Interior Design
- MCP
- Free APIs
- United Kingdom
- Company
website: https://www.paintdial.co.uk/
---
