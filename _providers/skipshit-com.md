---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote streamable-HTTP Model Context Protocol server (serverInfo skipshit-mcp 1.0.0, registry name com.skipshit/mcp) exposing three skiptracing tools: search_person_or_address, expand_person_record an'
  name: Skipshit MCP Server
  slug: skipshit-mcp-server
artifact_total: 14
common:
- group: build
  href: https://artifacts.apis.io/skipshit-com/integrations/skipshit-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skipshit-com-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/skipshit-com/plans/skipshit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skipshit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skipshit-com/conventions/skipshit-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skipshit-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skipshit-com/authentication/skipshit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skipshit-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/skipshit-com/lifecycle/skipshit-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skipshit-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/skipshit-com/llms/skipshit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skipshit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/skipshit-com/well-known/skipshit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skipshit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/skipshit-com/hosts/skipshit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skipshit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/skipshit-com/vendors/skipshit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skipshit-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skipshit-com/security/skipshit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skipshit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skipshit.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://skipshit.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://skipshit.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://skipshit.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skipshit.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skipshit.com/legal/privacy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://skipshit.com/legal/acceptable-use
created: '2026-11-30'
description: 'Skipshit is a skiptracing service delivered as an MCP (Model Context Protocol) server for Claude and ChatGPT. It brings people and property searches into the LLM conversation: users ask their assistant to look someone up and get phone numbers, email addresses, current and prior addresses, relatives, and property ownership history back in the same chat. Users sign up, paste a one-line config into their AI client, and pay per search with one-time prepaid packs and a free starter allowance, with no subscription.'
examples:
- key_count: 3
  name: Skipshit Mcp Initialize
  slug: skipshit-com-mcp-initialize
- key_count: 3
  name: Skipshit Mcp Tools List
  slug: skipshit-com-mcp-tools-list
image: https://skipshit.com/og/default.png
json_schemas:
- name: Expand Person Record input
  property_count: 2
  slug: skipshit-com-expand-person-record-input
- name: Expand Person Record output
  property_count: 5
  slug: skipshit-com-expand-person-record-output
- name: Search History & Detail input
  property_count: 4
  slug: skipshit-com-get-search-history-input
- name: Search History & Detail output
  property_count: 5
  slug: skipshit-com-get-search-history-output
- name: Person or Address Search input
  property_count: 9
  slug: skipshit-com-search-person-or-address-input
- name: Person or Address Search output
  property_count: 5
  slug: skipshit-com-search-person-or-address-output
layout: provider
mcp_servers:
- description: ''
  name: Skipshit MCP Server
  slug: mcp
modified: '2026-11-30'
name: Skipshit
nav: Providers
network: true
overview: 'Skipshit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skip Tracing, People Search, Property Records, and MCP.


  Skipshit''s developer surface includes authentication, pricing, signup flow, and 14 more developer resources.'
plans:
- name: Skipshit Plans Pricing
  plan_count: 5
  slug: skipshit-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Skipshit Rate Limits
  slug: skipshit-com-rate-limits
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 29.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.98
  coverage:
    artifact_dirs: 16
    catalog_earned: 58.0
    catalog_earned_first_party: 12.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 22.1
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 29.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Skipshit Authentication
  slug: skipshit-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Skipshit Domain Security
  slug: skipshit-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: skipshit-com
tags:
- Company
- Skip Tracing
- People Search
- Property Records
- MCP
- AI Assistant
- Data Enrichment
website: https://skipshit.com/
---
