---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    mcp_registry_listing: hosted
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PaintDial Agentic Access
  operation_count: 1
  slug: paintdial-co-uk-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://www.paintdial.co.uk
  baseurl_source: declared
  description: PaintDial provides a read-only remote MCP endpoint, described by a published OpenAPI document, for finding the closest UK paints to a named colour or hex value and looking up a single paint, with no s
  name: PaintDial API
  slug: paintdial-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/paintdial-co-uk/rate-limits/paintdial-co-uk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paintdial-co-uk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paintdial-co-uk/plans/paintdial-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paintdial-co-uk-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/paintdial-co-uk/mcp/paintdial-co-uk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/paintdial-co-uk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/paintdial-co-uk/agentic-access/paintdial-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paintdial-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/paintdial-co-uk/rules/paintdial-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/paintdial-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/paintdial-co-uk/errors/paintdial-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paintdial-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paintdial-co-uk/conformance/paintdial-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paintdial-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paintdial-co-uk/llms/paintdial-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paintdial-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/paintdial-co-uk/mcp/paintdial-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paintdial-co-uk-mcp.yml
- group: other
  href: https://artifacts.apis.io/paintdial-co-uk/hosts/paintdial-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paintdial-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/paintdial-co-uk/vendors/paintdial-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paintdial-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/paintdial-co-uk/security/paintdial-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paintdial-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paintdial.co.uk
- group: docs
  title: ''
  type: Documentation
  url: https://www.paintdial.co.uk/developers/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.paintdial.co.uk/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://www.paintdial.co.uk/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paintdial.co.uk/developers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paintdial.co.uk/privacy/
created: '2026-11-16'
description: PaintDial is a UK‑based service that lets users match any colour to the closest paints across more than 12,000 shades from 20 different paint brands sold in the United Kingdom. It was created by visual‑effects professional Will Phillips to simplify colour selection during home renovations, offering a free, ad‑free tool without user accounts. The site provides a colour library, room planner, and an API (MCP) for AI assistants, exposing endpoints like openapi.json and server.json. Data is sourced directly from brand colour specifications, and the service is funded by the creator and optional Ko‑fi donations.
image: https://www.paintdial.co.uk/share/home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.paintdial.co.uk.
  name: PaintDial MCP Server
  slug: paintdial-co-uk-mcp-yml
modified: '2026-11-27'
name: PaintDial
nav: Providers
network: true
overview: 'PaintDial publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Paint, Colour, Home Renovation, and United Kingdom.


  The PaintDial catalog on APIs.io includes 1 Spectral governance ruleset.


  PaintDial''s developer surface includes documentation, API reference, and 16 more developer resources.'
plans:
- name: PaintDial Plans Pricing
  plan_count: 1
  slug: paintdial-co-uk-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: PaintDial Rate Limits
  slug: paintdial-co-uk-rate-limits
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
  slug: paintdial-co-uk-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.0
  coverage:
    artifact_dirs: 16
    catalog_earned: 51.7
    catalog_earned_first_party: 8.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 59.3
    developer_ergonomics: 25.6
    discoverability: 66.7
    operational_transparency: 17.1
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
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PaintDial Domain Security
  slug: paintdial-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paintdial-co-uk
tags:
- Paint
- Colour
- Home Renovation
- United Kingdom
website: https://www.paintdial.co.uk
---
