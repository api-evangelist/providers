---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: No-auth remote MCP server (Streamable HTTP) over the creditcards.best database of US credit card offers, exposing six tools - search_cards, get_card, estimate_rewards, check_eligibility, compare_cards
  name: creditcards.best MCP Server
  slug: creditcards-best-mcp-server
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/creditcards-best/plans/creditcards-best-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/creditcards-best-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/creditcards-best/conventions/creditcards-best-conventions.yml
  title: ''
  type: Conventions
  url: conventions/creditcards-best-conventions.yml
- group: auth
  href: https://artifacts.apis.io/creditcards-best/authentication/creditcards-best-authentication.yml
  title: ''
  type: Authentication
  url: authentication/creditcards-best-authentication.yml
- group: agent
  href: https://artifacts.apis.io/creditcards-best/llms/creditcards-best-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/creditcards-best-llms.txt
- group: agent
  href: https://artifacts.apis.io/creditcards-best/mcp/creditcards-best-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/creditcards-best-mcp.yml
- group: other
  href: https://artifacts.apis.io/creditcards-best/hosts/creditcards-best-hosts.yml
  title: ''
  type: Hosts
  url: hosts/creditcards-best-hosts.yml
- group: build
  href: https://artifacts.apis.io/creditcards-best/integrations/creditcards-best-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/creditcards-best-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/creditcards-best/vendors/creditcards-best-vendors.yml
  title: ''
  type: Vendors
  url: vendors/creditcards-best-vendors.yml
- group: auth
  href: https://artifacts.apis.io/creditcards-best/security/creditcards-best-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creditcards-best-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://creditcards.best/
- group: docs
  title: ''
  type: Documentation
  url: https://creditcards.best/mcp-info
- group: agent
  title: ''
  type: LLMsTxt
  url: https://creditcards.best/llms.txt
created: '2026-11-04'
description: creditcards.best is a structured, sourced database of US credit card offers (170 cards; rates, fees, rewards rates, signup bonuses and eligibility signals) built to be read by people and queried by AI agents. It publishes a no-auth remote MCP server (Streamable HTTP at https://mcp.creditcards.best) with tools for searching, comparing, eligibility checks and rewards estimation, and ranks cards by fit for the user's spending rather than by affiliate placement fees.
image: https://creditcards.best/og.png
json_schemas:
- name: check_eligibility input
  property_count: 3
  slug: creditcards-best-check-eligibility-input
- name: compare_cards input
  property_count: 1
  slug: creditcards-best-compare-cards-input
- name: estimate_rewards input
  property_count: 5
  slug: creditcards-best-estimate-rewards-input
- name: get_apply_link input
  property_count: 1
  slug: creditcards-best-get-apply-link-input
- name: get_card input
  property_count: 1
  slug: creditcards-best-get-card-input
- name: search_cards input
  property_count: 13
  slug: creditcards-best-search-cards-input
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.creditcards.best over streamable HTTP; 6 tools listed.
  name: creditcards.best MCP Server
  slug: creditcards-best
modified: '2026-11-04'
name: creditcards.best
nav: Providers
network: true
overview: 'creditcards.best is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Credit Cards, Personal Finance, Financial Data, and MCP.


  creditcards.best''s developer surface includes authentication, documentation, and 10 more developer resources.'
plans:
- name: creditcards.best Plans Pricing
  plan_count: 1
  slug: creditcards-best-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: creditcards.best Rate Limits
  slug: creditcards-best-rate-limits
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.01
      facet: regulatory
      mean: 19.5
      score: 6.1
      weight: 0.15
    base: 18.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.65
  coverage:
    artifact_dirs: 14
    catalog_earned: 54.0
    catalog_earned_first_party: 8.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 14.3
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: creditcards.best Authentication
  slug: creditcards-best-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: creditcards.best Domain Security
  slug: creditcards-best-domain-security
  summary_line: TLSv1.3 · HSTS
slug: creditcards-best
tags:
- Company
- Credit Cards
- Personal Finance
- Financial Data
- MCP
- AI Agents
- Rewards
website: https://creditcards.best/
---
