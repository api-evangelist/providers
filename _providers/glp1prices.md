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
    agent_card: flavored
    agent_skills: false
    agentic_access: false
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
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.6
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 3
common:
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
  url: https://glp1prices.co/llms.txt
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
  url: https://glp1prices.co/openapi.json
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
layout: provider
mcp_servers:
- description: Remote MCP server at glp1prices.co.
  name: GLP1Prices.co MCP Server
  slug: glp1prices-mcp-yml
modified: '2026-12-05'
name: GLP1Prices.co
nav: Providers
network: true
overview: 'GLP1Prices.co is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pricing, Pharmaceuticals, and Data.


  GLP1Prices.co''s developer surface includes pricing, API reference, documentation, getting-started guide, and 12 more developer resources.'
plans:
- name: GLP1Prices.co Plans Pricing
  plan_count: 4
  slug: glp1prices-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 24.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.29
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 65.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glp1prices/glp1prices-2026-12-08T212550.png
security:
- kind: domain-security
  name: GLP1Prices.co Domain Security
  slug: glp1prices-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: glp1prices
tags:
- Company
- Healthcare
- Pricing
- Pharmaceuticals
- Data
website: https://glp1prices.co
---
