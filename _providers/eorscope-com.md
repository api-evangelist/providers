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
  band: human-only
  dimensions:
    agent_card: false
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
    markdown_negotiation: true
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
  score: 4.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public remote Model Context Protocol server (Streamable HTTP, no key) that returns the statutory employer cost of a salary by country, with sources and check dates, plus comparisons, budget inversion,
  name: EOR Scope MCP Server
  slug: eorscope-mcp
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/eorscope-com/integrations/eorscope-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/eorscope-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/eorscope-com/packages/eorscope-com-packages.yml
  title: ''
  type: SDKs
  url: packages/eorscope-com-packages.yml
- group: build
  href: https://artifacts.apis.io/eorscope-com/packages/eorscope-com-packages.yml
  title: ''
  type: Packages
  url: packages/eorscope-com-packages.yml
- group: commercial
  href: https://artifacts.apis.io/eorscope-com/plans/eorscope-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eorscope-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/eorscope-com/llms/eorscope-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eorscope-com-llms.txt
- group: other
  href: https://artifacts.apis.io/eorscope-com/hosts/eorscope-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eorscope-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/eorscope-com/vendors/eorscope-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eorscope-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eorscope-com/security/eorscope-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eorscope-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eorscope.com/
- group: other
  title: ''
  type: Sitemap
  url: https://eorscope.com/sitemap-index.xml
- group: company
  title: ''
  type: About
  url: https://eorscope.com/about/
- group: docs
  title: ''
  type: Documentation
  url: https://eorscope.com/methodology/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eorscope.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eorscope.com/legal/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eorscope
- group: operate
  title: ''
  type: StatusPage
  url: https://eorscope.instatus.com/
created: '2026-11-06'
description: EOR Scope is a free, independent Employer of Record cost calculator and comparison site. It publishes the statutory employer charges for each country it covers, with sources and check dates, alongside the dated published fees of the main EOR providers, so a buyer can see the real monthly cost of a hire before booking a demo. No account or plan is required; the prices on the site are those of the EOR providers it compares. The statutory dataset is open under CC BY 4.0, and a public remote MCP server lets AI assistants compute employer cost by country and salary.
image: https://eorscope.com/og/home.png
layout: provider
mcp_servers:
- description: 'Official EOR Scope MCP server: statutory employer cost by country and salary, with sources and check dates, before any Employer of Record fee. Read-only tools, free, no account.'
  name: EOR Scope MCP server
  slug: eor-scope-mcp-server
modified: '2026-12-02'
name: EOR Scope
nav: Providers
network: true
overview: 'EOR Scope is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Employer of Record, Cost Calculator, International Hiring, Salary Comparison, and Human Resources.


  EOR Scope''s developer surface includes documentation and 15 more developer resources.'
plans:
- name: EOR Scope Plans Pricing
  plan_count: 1
  slug: eorscope-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 18.8
      score: 10.7
      weight: 0.15
    base: 18.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EOR Scope Domain Security
  slug: eorscope-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eorscope-com
tags:
- Employer of Record
- Cost Calculator
- International Hiring
- Salary Comparison
- Human Resources
website: https://eorscope.com/
---
