---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  score: 7.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: RentalAnalytics Agentic Access
  operation_count: 1
  slug: rentalanalytics-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: MCP JSON-RPC endpoint providing rental analytics tools such as rent estimates, cap rate, cash flow, and market data.
  name: RentalAnalytics MCP
  slug: rentalanalytics-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/rentalanalytics-com/agentic-access/rentalanalytics-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rentalanalytics-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rentalanalytics-com/plans/rentalanalytics-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rentalanalytics-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rentalanalytics-com/rules/rentalanalytics-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rentalanalytics-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rentalanalytics-com/vocabulary/rentalanalytics-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rentalanalytics-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rentalanalytics-com/errors/rentalanalytics-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rentalanalytics-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rentalanalytics-com/conformance/rentalanalytics-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rentalanalytics-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rentalanalytics-com/llms/rentalanalytics-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rentalanalytics-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/rentalanalytics-com/mcp/rentalanalytics-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rentalanalytics-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rentalanalytics-com/well-known/rentalanalytics-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rentalanalytics-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rentalanalytics-com/hosts/rentalanalytics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rentalanalytics-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rentalanalytics-com/vendors/rentalanalytics-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rentalanalytics-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rentalanalytics-com/security/rentalanalytics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentalanalytics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rentalanalytics.com/
- group: docs
  title: ''
  type: APIReference
  url: https://rentalanalytics.com/mcp/
- group: company
  title: ''
  type: Blog
  url: https://rentalanalytics.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://rentalanalytics.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rentalanalytics.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rentalanalytics.com/legal/terms
created: '2026-11-23'
description: RentalAnalytics provides public-data rental intelligence tools for landlords, analysts, and researchers. It offers free client‑side calculators and dashboards using HUD, Census, and BLS data, labeled HUD FY2027 vintage, and includes rent estimates, cap rate, cash flow, and market analysis tools. The service is intended for informational purposes only and does not constitute investment or legal advice.
image: https://rentalanalytics.com/assets/img/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at rentalanalytics.com.
  name: RentalAnalytics MCP Server
  slug: rentalanalytics-com-mcp-yml
modified: '2026-11-23'
name: RentalAnalytics
nav: Providers
network: true
overview: 'RentalAnalytics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Data Analytics, Rental Tools, and Public Data.


  The RentalAnalytics catalog on APIs.io includes 1 Spectral governance ruleset.


  RentalAnalytics'' developer surface includes API reference, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: RentalAnalytics Plans Pricing
  plan_count: 3
  slug: rentalanalytics-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: RentalAnalytics API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: rentalanalytics-com-rules
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 13.3
      score: 13.1
      weight: 0.15
    base: 22.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.19
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RentalAnalytics Domain Security
  slug: rentalanalytics-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rentalanalytics-com
tags:
- Company
- Real Estate
- Data Analytics
- Rental Tools
- Public Data
website: https://rentalanalytics.com/
---
