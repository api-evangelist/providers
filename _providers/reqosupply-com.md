---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
  score: 3.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Cintra Supply Agentic Access
  operation_count: 1
  slug: reqosupply-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Submit a BOM for a priced quote via the Cintra Supply Quote Desk API.
  name: Quote Desk
  slug: quote-desk
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/reqosupply-com/agentic-access/reqosupply-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reqosupply-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/reqosupply-com/rules/reqosupply-com-rules.yml
  title: ''
  type: Spectral
  url: rules/reqosupply-com-rules.yml
- group: design
  href: https://artifacts.apis.io/reqosupply-com/errors/reqosupply-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reqosupply-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reqosupply-com/conformance/reqosupply-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reqosupply-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reqosupply-com/llms/reqosupply-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reqosupply-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/reqosupply-com/mcp/reqosupply-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reqosupply-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/reqosupply-com/hosts/reqosupply-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reqosupply-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/reqosupply-com/vendors/reqosupply-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reqosupply-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cintrasupply.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cintrasupply.com/privacy
- group: auth
  href: https://artifacts.apis.io/reqosupply-com/security/reqosupply-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reqosupply-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reqosupply.com/
created: '2026-11-23'
description: Cintra Supply is a wholesale distributor offering industrial and operational supplies with rapid quoting. Their platform lets customers submit BOMs, PDFs, or spreadsheets and receive line‑item pricing within minutes. They ship nationwide with no minimum order, provide consolidated invoicing, and support AI agents via MCP integration. The service covers power equipment, IT hardware, safety gear, and more, targeting government, data centers, manufacturers, and contractors across the United States.
image: https://www.cintrasupply.com/static/og-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.cintrasupply.com.
  name: Cintra Supply MCP Server
  slug: reqosupply-com-mcp-yml
modified: '2026-11-23'
name: Cintra Supply
nav: Providers
network: true
overview: 'Cintra Supply is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Wholesale, Industrial Supply, Procurement, B2B, and United States.


  The Cintra Supply catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Cintra Supply API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: reqosupply-com-rules
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 13.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.96
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cintra Supply Domain Security
  slug: reqosupply-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reqosupply-com
tags:
- Wholesale
- Industrial Supply
- Procurement
- B2B
- United States
website: https://reqosupply.com/
---
