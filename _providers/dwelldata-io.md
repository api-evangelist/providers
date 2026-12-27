---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DwellData Agentic Access
  operation_count: 11
  slug: dwelldata-io-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- description: 'Public remote Model Context Protocol endpoint over streamable HTTP with no authentication. It exposes free tools that return live coverage, pricing, schema notes and sample records, and x402 purchase '
  name: DwellData MCP Server
  slug: dwelldata-mcp-server
- baseURL: https://dwelldata.io
  baseurl_source: declared
  description: The Auctions API from DwellData, for auctions.
  name: DwellData Auctions API
  slug: dwelldata-io-auctions-api
- baseURL: https://dwelldata.io
  baseurl_source: declared
  description: The Deals API from DwellData, for deals.
  name: DwellData Deals API
  slug: dwelldata-io-deals-api
- baseURL: https://dwelldata.io
  baseurl_source: declared
  description: The Leads API from DwellData, for leads.
  name: DwellData Leads API
  slug: dwelldata-io-leads-api
- baseURL: https://dwelldata.io
  baseurl_source: declared
  description: The Lookup API from DwellData, for lookup.
  name: DwellData Lookup API
  slug: dwelldata-io-lookup-api
- baseURL: https://dwelldata.io
  baseurl_source: declared
  description: The Meta API from DwellData, for meta.
  name: DwellData Meta API
  slug: dwelldata-io-meta-api
- baseURL: https://dwelldata.io
  baseurl_source: declared
  description: The Signals API from DwellData, for signals.
  name: DwellData Signals API
  slug: dwelldata-io-signals-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/dwelldata-io/agentic-access/dwelldata-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dwelldata-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dwelldata-io/plans/dwelldata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dwelldata-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dwelldata-io/rules/dwelldata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/dwelldata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/dwelldata-io/conventions/dwelldata-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dwelldata-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dwelldata-io/authentication/dwelldata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dwelldata-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/dwelldata-io/errors/dwelldata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dwelldata-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dwelldata-io/conformance/dwelldata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dwelldata-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/dwelldata-io/overlays/dwelldata-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dwelldata-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dwelldata-io/llms/dwelldata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dwelldata-io-llms.txt
- group: other
  href: https://artifacts.apis.io/dwelldata-io/a2a/dwelldata-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dwelldata-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/dwelldata-io/mcp/dwelldata-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dwelldata-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dwelldata-io/well-known/dwelldata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dwelldata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/dwelldata-io/hosts/dwelldata-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dwelldata-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/dwelldata-io/integrations/dwelldata-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dwelldata-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dwelldata-io/vendors/dwelldata-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dwelldata-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dwelldata-io/security/dwelldata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dwelldata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dwelldata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://dwelldata.io/llms.txt
- group: other
  title: ''
  type: APICatalog
  url: https://dwelldata.io/.well-known/api-catalog
- group: commercial
  title: ''
  type: Pricing
  url: https://dwelldata.io/buy
- group: other
  title: ''
  type: X-x402
  url: https://dwelldata.io/.well-known/x402.json
created: '2026-12-24'
description: DwellData is a pay-per-call real estate data API built for AI agents. It sells deal-level US small-multifamily listings with typed underwriting (HUD-SAFMR-based NOI, cap rate and DSCR with machine-readable rationales and Hot/Warm/Pass scoring), county tax-delinquency distress signals, sheriff-sale foreclosure auction calendars, scored off-market seller leads and per-property reports. Paid endpoints settle per request over x402 in USDC on Base with no signup or API key, a public MCP endpoint exposes free catalog and how-to-buy tools, and the company also sells CSV lead and new-business lists to human buyers.
layout: provider
mcp_servers:
- description: Remote MCP server at dwelldata.io over streamable HTTP; 2 tools listed.
  name: DwellData MCP Server
  slug: dwelldata-real-estate
modified: '2026-12-24'
name: DwellData
nav: Providers
network: true
overview: 'DwellData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auctions API, Deals API, Leads API, and 4 more. Tagged areas include Company, Real Estate, Multifamily, Property Data, and x402.


  The DwellData catalog on APIs.io includes 1 Spectral governance ruleset.


  DwellData''s developer surface includes authentication, documentation, pricing, and 18 more developer resources.'
plans:
- name: DwellData Plans Pricing
  plan_count: 10
  slug: dwelldata-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: DwellData Rate Limits
  slug: dwelldata-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: DwellData API Rules
  rule_count: 28
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 2
  slug: dwelldata-io-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 19.5
      score: 9.3
      weight: 0.15
    base: 35.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.13
  coverage:
    artifact_dirs: 21
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 57.3
    developer_ergonomics: 20.9
    discoverability: 81.7
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: DwellData Authentication
  slug: dwelldata-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: DwellData Domain Security
  slug: dwelldata-io-domain-security
  summary_line: TLSv1.3
slug: dwelldata-io
tags:
- Company
- Real Estate
- Multifamily
- Property Data
- x402
- Agentic Payments
- MCP
- Foreclosures
- Leads
website: https://dwelldata.io/
---
