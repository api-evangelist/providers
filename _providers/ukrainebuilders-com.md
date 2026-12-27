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
  score: 6.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ukraine Builders Agentic Access
  operation_count: 3
  slug: ukrainebuilders-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: Ukraine reconstruction tenders and awarded contracts from Prozorro, World Bank, EU TED and EBRD. Provides MCP endpoint and JSON feeds.
  name: Ukraine Builders API
  slug: ukraine-builders-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/ukrainebuilders-com/agentic-access/ukrainebuilders-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ukrainebuilders-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ukrainebuilders-com/plans/ukrainebuilders-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ukrainebuilders-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ukrainebuilders-com/rules/ukrainebuilders-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ukrainebuilders-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ukrainebuilders-com/conformance/ukrainebuilders-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ukrainebuilders-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ukrainebuilders-com/llms/ukrainebuilders-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ukrainebuilders-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ukrainebuilders-com/mcp/ukrainebuilders-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ukrainebuilders-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/ukrainebuilders-com/hosts/ukrainebuilders-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ukrainebuilders-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ukrainebuilders-com/vendors/ukrainebuilders-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ukrainebuilders-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ukrainebuilders.com/terms
- group: operate
  title: ''
  type: Support
  url: https://ukrainebuilders.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ukrainebuilders.com/privacy
- group: auth
  href: https://artifacts.apis.io/ukrainebuilders-com/security/ukrainebuilders-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ukrainebuilders-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ukrainebuilders.com
- group: docs
  title: ''
  type: Documentation
  url: https://ukrainebuilders.com/developers
created: '2026-12-13'
description: Ukraine Builders operates a daily‑updated portal that aggregates reconstruction‑related public tenders, contract awards and upcoming projects from the World Bank, EU TED, the EBRD and Ukraine’s Prozorro system. It provides the data and guides to foreign and Ukrainian companies that want to find procurement opportunities or partners for rebuilding work in Ukraine.
image: https://ukrainebuilders.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at ukrainebuilders.com.
  name: Ukraine Builders MCP Server
  slug: ukrainebuilders-com-mcp-yml
modified: '2026-12-13'
name: Ukraine Builders
nav: Providers
network: true
overview: 'Ukraine Builders is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tenders, Procurement, Construction, Energy, and Public Contracts.


  The Ukraine Builders catalog on APIs.io includes 1 Spectral governance ruleset.


  Ukraine Builders'' developer surface includes support, documentation, and 12 more developer resources.'
plans:
- name: Ukraine Builders Plans Pricing
  plan_count: 2
  slug: ukrainebuilders-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Ukraine Builders API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: ukrainebuilders-com-rules
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 13.2
      score: 11.3
      weight: 0.15
    base: 19.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.0
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ukraine Builders Domain Security
  slug: ukrainebuilders-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ukrainebuilders-com
tags:
- Tenders
- Procurement
- Construction
- Energy
- Public Contracts
- Reconstruction
website: https://ukrainebuilders.com
---
