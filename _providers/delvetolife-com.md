---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Free, read-only remote MCP server (Streamable HTTP, no account, API key or sign-in) exposing Delve to Life dress-code guides, outfit formulas, colour combinations and guide search to MCP clients such '
  name: Delve to Life MCP Server
  slug: delve-to-life-mcp-server
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/delvetolife-com/plans/delvetolife-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/delvetolife-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/delvetolife-com/conventions/delvetolife-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/delvetolife-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/delvetolife-com/authentication/delvetolife-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/delvetolife-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/delvetolife-com/llms/delvetolife-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/delvetolife-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/delvetolife-com/mcp/delvetolife-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/delvetolife-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/delvetolife-com/well-known/delvetolife-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/delvetolife-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/delvetolife-com/hosts/delvetolife-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/delvetolife-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/delvetolife-com/vendors/delvetolife-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/delvetolife-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/delvetolife-com/security/delvetolife-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delvetolife-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://delvetolife.com/
- group: docs
  title: ''
  type: Documentation
  url: https://delvetolife.com/ai/
- group: company
  title: ''
  type: About
  url: https://delvetolife.com/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://delvetolife.com/privacy
- group: other
  href: https://artifacts.apis.io/delvetolife-com/privacy/delvetolife-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/delvetolife-com-privacy-policy.yml
created: '2026-11-05'
description: Delve to Life (delvetolife.com) is an independent English-language style reference project that explains clothing names with side-by-side illustrated pictures, converts clothing and shoe sizes across US, UK, EU, Japan, Korea and China, explains dress codes from casual to white tie, and suggests what to wear by weather and occasion. It publishes a free, read-only remote MCP server (Streamable HTTP, no account or API key) exposing its dress-code guides, outfit formulas and colour combinations to AI assistants.
examples:
- key_count: 3
  name: Delve to Life Mcp Tools List
  slug: delvetolife-com-mcp-tools-list
image: https://delvetolife.com/assets/everyday-style-editorial-1200.jpg
json_schemas:
- name: Delvetolife Com Colour Combinations Input
  property_count: 1
  slug: delvetolife-com-colour-combinations-input
- name: Delvetolife Com Explain Dress Code Input
  property_count: 1
  slug: delvetolife-com-explain-dress-code-input
- name: Delvetolife Com List Dress Codes Input
  property_count: 0
  slug: delvetolife-com-list-dress-codes-input
- name: Delvetolife Com Search Guides Input
  property_count: 2
  slug: delvetolife-com-search-guides-input
- name: Delvetolife Com Suggest Outfit Input
  property_count: 3
  slug: delvetolife-com-suggest-outfit-input
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.delvetolife.com over streamable HTTP; 5 tools listed.
  name: Delve to Life MCP Server
  slug: delve-to-life
modified: '2026-11-05'
name: Delve to Life
nav: Providers
network: true
overview: 'Delve to Life is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Clothing, Size Charts, and Dress Codes.


  Delve to Life''s developer surface includes authentication, documentation, and 12 more developer resources.'
plans:
- name: Delve to Life Plans Pricing
  plan_count: 1
  slug: delvetolife-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Delve to Life Rate Limits
  slug: delvetolife-com-rate-limits
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 17.9
      score: 9.3
      weight: 0.15
    base: 21.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.93
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.0
    catalog_earned_first_party: 8.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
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
  previous_composite: 19.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Delve to Life Authentication
  slug: delvetolife-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Delve to Life Domain Security
  slug: delvetolife-com-domain-security
  summary_line: TLSv1.3
slug: delvetolife-com
tags:
- Company
- Fashion
- Clothing
- Size Charts
- Dress Codes
- Style Guides
- MCP
- AI Assistant
website: https://delvetolife.com/
---
