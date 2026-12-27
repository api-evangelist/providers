---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-http MCP server with read-only tools to list covered Italian dishes, read the editor-set spec for a dish, find the easiest rule-abiding recipe within time, ingredient or equipment li
  name: imcooking MCP Server
  slug: imcooking-mcp-server
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/cookiewarrior-io/conventions/cookiewarrior-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cookiewarrior-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cookiewarrior-io/authentication/cookiewarrior-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cookiewarrior-io-authentication.yml
- group: other
  href: https://artifacts.apis.io/cookiewarrior-io/hosts/cookiewarrior-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cookiewarrior-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/cookiewarrior-io/vendors/cookiewarrior-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cookiewarrior-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cookiewarrior-io/security/cookiewarrior-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cookiewarrior-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imcooking.cookiewarrior.io/
- group: docs
  title: ''
  type: Documentation
  url: https://imcooking.cookiewarrior.io/how
- group: company
  title: ''
  type: Blog
  url: https://www.cookiewarrior.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emiljns
created: '2026-12-24'
description: imcooking is a recipe-authenticity service built by Emil Jensen (Cookiewarrior, Copenhagen) that picks the easiest recipe that still counts as the real Italian dish. Each dish has editor-set rules taken from registered recipes (Accademia Italiana della Cucina), official specifications such as EU STG specifications, and historical cookbooks; real recipes are checked against those rules and ranked by a fixed effort score. It is exposed to AI assistants as a free, anonymous, read-only remote MCP server listed in the official MCP registry.
image: https://www.cookiewarrior.io/og-peely.png
layout: provider
mcp_servers:
- description: Hosted remote MCP server that picks the easiest recipe that still counts as the real Italian dish, checked against editor-set rules taken from registered recipes, official specifications and historica
  name: imcooking MCP Server
  slug: imcooking
modified: '2026-12-24'
name: imcooking
nav: Providers
network: true
overview: 'imcooking is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Recipes, Food, and Cooking.


  imcooking''s developer surface includes authentication, documentation, engineering blog, and 6 more developer resources.'
plans:
- name: imcooking Plans Pricing
  plan_count: 0
  slug: cookiewarrior-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: imcooking Rate Limits
  slug: cookiewarrior-io-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 12.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.85
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 68.3
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: imcooking Authentication
  slug: cookiewarrior-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: imcooking Domain Security
  slug: cookiewarrior-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cookiewarrior-io
tags:
- Company
- MCP
- Recipes
- Food
- Cooking
- Italian Cuisine
- AI Agents
website: https://imcooking.cookiewarrior.io/
---
