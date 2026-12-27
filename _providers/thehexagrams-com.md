---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/thehexagrams-com/llms/thehexagrams-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thehexagrams-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/thehexagrams-com/mcp/thehexagrams-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thehexagrams-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/thehexagrams-com/hosts/thehexagrams-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thehexagrams-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thehexagrams-com/vendors/thehexagrams-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thehexagrams-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thehexagrams-com/security/thehexagrams-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thehexagrams-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thehexagrams.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://thehexagrams.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thehexagrams.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thehexagrams.com/privacy/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://thehexagrams.com/mcp
  - status: 403
    url: https://thehexagrams.com/
  reason: no-developer-program
  state: none
created: '2026-11-25'
description: The Hexagrams provides a free online I Ching (Book of Changes) casting tool that runs entirely in the browser. Users can cast hexagrams using three coins, view the traditional Zhouyi text and James Legge’s 1899 public‑domain translation, and access a BaZi (Four Pillars) chart calculator. No account or email is required for basic readings, and a paid deep reading is available for a one‑time $4.99 fee. The service emphasizes privacy, processing all throws locally, and offers clear pricing, terms, and privacy policies.
layout: provider
mcp_servers:
- description: Remote MCP server at thehexagrams.com.
  name: The Hexagrams MCP Server
  slug: thehexagrams-com-mcp-yml
modified: '2026-11-25'
name: The Hexagrams
nav: Providers
network: true
overview: 'The Hexagrams is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include iching, Divination, BA ZI, and Astrology.


  The Hexagrams'' developer surface includes pricing and 8 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.95
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Hexagrams Domain Security
  slug: thehexagrams-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: thehexagrams-com
tags:
- iching
- Divination
- BA ZI
- Astrology
website: https://thehexagrams.com/
---
