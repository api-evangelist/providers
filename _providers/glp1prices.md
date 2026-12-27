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
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GLP1Prices.co Agentic Access
  operation_count: 7
  slug: glp1prices-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://glp1prices.co
  baseurl_source: declared
  description: 'Read-only REST API over the GLP1Prices.co daily index of US cash prices for compounded and brand-name GLP-1 medications (tirzepatide, semaglutide, Zepbound, Wegovy, Mounjaro): search prices, compare p'
  name: GLP1Prices.co Price Index API
  slug: glp1prices-price-index-api
- description: Remote Model Context Protocol server for the GLP1Prices.co price index, exposing price search, comparison, deals, HSA/FSA, Canada pricing, clinic matching by state and titration cost calculators as ag
  name: GLP1Prices.co MCP Server
  slug: glp1prices-mcp-server
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/glp1prices/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/glp1prices/agentic-access/glp1prices-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/glp1prices-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/glp1prices/rules/glp1prices-rules.yml
  title: ''
  type: Spectral
  url: rules/glp1prices-rules.yml
- group: design
  href: https://artifacts.apis.io/glp1prices/errors/glp1prices-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/glp1prices-problem-types.yml
- group: design
  href: https://artifacts.apis.io/glp1prices/conformance/glp1prices-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glp1prices-conformance.yml
- group: company
  title: ''
  type: Blog
  url: https://glp1prices.co/blog
- group: commercial
  href: https://artifacts.apis.io/glp1prices/plans/glp1prices-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glp1prices-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/glp1prices/llms/glp1prices-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glp1prices-llms.txt
- group: other
  href: https://artifacts.apis.io/glp1prices/a2a/glp1prices-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/glp1prices-a2a.yml
- group: agent
  href: https://artifacts.apis.io/glp1prices/mcp/glp1prices-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/glp1prices-mcp.yml
- group: agent
  href: https://artifacts.apis.io/glp1prices/well-known/glp1prices-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glp1prices-well-known.yml
- group: other
  href: https://artifacts.apis.io/glp1prices/hosts/glp1prices-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glp1prices-hosts.yml
- group: other
  href: https://artifacts.apis.io/glp1prices/vendors/glp1prices-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glp1prices-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glp1prices.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glp1prices.co/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://glp1prices.co/tirzepatide/plans
- group: docs
  title: ''
  type: APIReference
  url: https://glp1prices.co/openapi.json
- group: auth
  href: https://artifacts.apis.io/glp1prices/security/glp1prices-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glp1prices-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glp1prices.co
- group: docs
  title: ''
  type: Documentation
  url: https://glp1prices.co/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://glp1prices.co/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://glp1prices.co/developers
created: '2026-12-05'
description: GLP1Prices.co provides a daily index of cash prices charged by US providers for GLP‑1 receptor agonist medications, including compounded tirzepatide and semaglutide as well as brand‑name versions. The site aggregates data from over 500 providers, offering per‑dose and per‑month pricing, methodology details, and links to source datasets, enabling transparent comparison of treatment costs across the United States.
image: https://glp1prices.co/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at glp1prices.co; 16 tools listed.
  name: GLP1Prices.co MCP server
  slug: glp1prices-co-mcp-server
modified: '2026-12-16'
name: GLP1Prices.co
nav: Providers
network: true
overview: 'GLP1Prices.co publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Price Index API, and 1 more. Tagged areas include Company, Healthcare, Pricing, Pharmaceuticals, and Data.


  The GLP1Prices.co catalog on APIs.io includes 1 Spectral governance ruleset.


  GLP1Prices.co''s developer surface includes engineering blog, pricing, API reference, documentation, getting-started guide, and 17 more developer resources.'
plans:
- name: GLP1Prices.co Plans Pricing
  plan_count: 4
  slug: glp1prices-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: GLP1Prices.co API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: glp1prices-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 43.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.82
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 56.3
    developer_ergonomics: 41.3
    discoverability: 91.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/glp1prices/glp1prices-2026-12-08T212550.png
security:
- kind: domain-security
  name: GLP1Prices.co Domain Security
  slug: glp1prices-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: compare-glp1-prices
  slug: glp1prices-compare-glp1-prices
  url: https://artifacts.apis.io/glp1prices/skills/glp1prices-compare-glp1-prices.md
slug: glp1prices
tags:
- Company
- Healthcare
- Pricing
- Pharmaceuticals
- Data
website: https://glp1prices.co
---
