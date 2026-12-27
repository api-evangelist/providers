---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides time conversion utilities as documented in the developer portal. No public OpenAPI spec found.
  name: Epoch Calculator API
  slug: epoch-calculator-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/epochcalc-com/llms/epochcalc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epochcalc-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/epochcalc-com/mcp/epochcalc-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/epochcalc-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/epochcalc-com/hosts/epochcalc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epochcalc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/epochcalc-com/vendors/epochcalc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epochcalc-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://epochcalc.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://epochcalc.com/blog/tag/developers
- group: company
  title: ''
  type: Blog
  url: https://epochcalc.com/blog
- group: auth
  href: https://artifacts.apis.io/epochcalc-com/security/epochcalc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epochcalc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epochcalc.com/
- group: docs
  title: ''
  type: APIReference
  url: https://epochcalc.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://epochcalc.com/about
- group: operate
  title: ''
  type: Support
  url: https://epochcalc.com/contact
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; the developer portal only contains HTML pages.
  evidence:
  - status: 200
    url: https://epochcalc.com/blog/tag/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Epoch Calculator provides a live Unix epoch clock, timestamp conversion, epoch math, ISO 8601 formatting, cron testing, and various time‑zone tools. It runs entirely in the browser, requires no sign‑up, and offers free utilities for developers and anyone needing quick time calculations. The site also includes world clock, meeting planner, date duration, age calculator, and countdown features, all powered by client‑side JavaScript.
image: https://epochcalc.com/og/home.svg
layout: provider
mcp_servers:
- description: Remote MCP server at epochcalc.com.
  name: Epoch Calculator MCP Server
  slug: epochcalc-com-mcp-yml
modified: '2026-11-07'
name: Epoch Calculator
nav: Providers
network: true
overview: 'Epoch Calculator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Time, Utilities, JavaScript, Free, and Open Source.


  Epoch Calculator''s developer surface includes engineering blog, API reference, getting-started guide, support, and 8 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 15.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Epoch Calculator Domain Security
  slug: epochcalc-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: epochcalc-com
tags:
- Time
- Utilities
- JavaScript
- Free
- Open Source
website: https://epochcalc.com/
---
