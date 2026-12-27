---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: near-conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Mortgage calculators for AI assistants via MCP server.
  name: Arthr MCP API
  slug: arthr-mcp-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/arthr-com-au/llms/arthr-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arthr-com-au-llms.txt
- group: other
  href: https://artifacts.apis.io/arthr-com-au/a2a/arthr-com-au-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/arthr-com-au-a2a.yml
- group: agent
  href: https://artifacts.apis.io/arthr-com-au/mcp/arthr-com-au-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arthr-com-au-mcp.yml
- group: other
  href: https://artifacts.apis.io/arthr-com-au/hosts/arthr-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arthr-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/arthr-com-au/vendors/arthr-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arthr-com-au-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.arthr.com.au
- group: auth
  href: https://artifacts.apis.io/arthr-com-au/security/arthr-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arthr-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arthr.com.au/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arthr.com.au/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arthr.com.au/privacy
- group: commercial
  href: https://artifacts.apis.io/arthr-com-au/terms/arthr-com-au-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arthr-com-au-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arthr-com-au/privacy/arthr-com-au-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arthr-com-au-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arthr-com-au/eligibility/arthr-com-au-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arthr-com-au-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arthr-com-au/ai-preferences/arthr-com-au-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arthr-com-au-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arthr-com-au/data-license/arthr-com-au-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arthr-com-au-data-license.yml
created: '2026-11-01'
description: Arthr is an Australian mortgage brokerage that leverages AI to help the next generation of Australians secure home loans, refinance, and manage mortgage-related costs. Founded by Graeme Pillemer and Jeremy Fisher, the service is provided through 1st Street Financial, a licensed credit representative (ABN 39 697 205 486, Credit Rep No 490057, ACL 389328).
image: https://www.arthr.com.au/brand-kit/logos/mark-1024.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.arthr.com.au.
  name: Arthr MCP Server
  slug: arthr-com-au-mcp-yml
modified: '2026-11-01'
name: Arthr
nav: Providers
network: true
overview: Arthr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mortgage, Brokerage, Artificial Intelligence, Australia, and Fintech.
plans:
- name: Arthr Plans Pricing
  plan_count: 0
  slug: arthr-com-au-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Arthr Rate Limits
  slug: arthr-com-au-rate-limits
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 20.6
      score: 13.4
      weight: 0.15
    base: 15.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.66
  coverage:
    artifact_dirs: 28
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arthr-com-au/arthr-com-au-2026-12-08T192856.png
security:
- kind: authentication
  name: Arthr Authentication
  slug: arthr-com-au-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Arthr Domain Security
  slug: arthr-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arthr-com-au
tags:
- Mortgage
- Brokerage
- Artificial Intelligence
- Australia
- Fintech
website: https://arthr.com.au/
---
