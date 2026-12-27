---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free, read-only Streamable-HTTP MCP server (com.destinymatrixguide/matrix) with tools to calculate a personal 22-Arcana Destiny Matrix chart, a two-person compatibility matrix, and to look up Karmic T
  name: Destiny Matrix Guide MCP Server
  slug: destiny-matrix-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/destinymatrixguide-com/plans/destinymatrixguide-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/destinymatrixguide-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/destinymatrixguide-com/llms/destinymatrixguide-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/destinymatrixguide-com-llms.txt
- group: build
  href: https://artifacts.apis.io/destinymatrixguide-com/mcp/destinymatrixguide-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/destinymatrixguide-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/destinymatrixguide-com/hosts/destinymatrixguide-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/destinymatrixguide-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/destinymatrixguide-com/vendors/destinymatrixguide-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/destinymatrixguide-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/destinymatrixguide
- group: auth
  href: https://artifacts.apis.io/destinymatrixguide-com/security/destinymatrixguide-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/destinymatrixguide-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://destinymatrixguide.com/
- group: docs
  title: ''
  type: Documentation
  url: https://destinymatrixguide.com/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://destinymatrixguide.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://destinymatrixguide.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://destinymatrixguide.com/terms
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://destinymatrixguide.com/api/mcp
  - status: 200
    url: https://destinymatrixguide.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: 'Destiny Matrix Guide (branded on its site as Matrix of Destiny, destinymatrixguide.com) is a numerology and esoteric reading service that calculates Destiny Matrix (Matrix of Destiny) charts from a birth date: 22 Major Arcana energies, Karmic Tail, Love and Money lines, 7-chakra map and couple compatibility, with paid PDF reports. For developers it runs an official, free, read-only Streamable-HTTP MCP server (com.destinymatrixguide/matrix, listed in the official MCP Registry and on Glama) needing no API key, backed by a 100-year (1926-2025) Gregorian Karmic Tail rarity dataset.'
image: https://destinymatrixguide.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at destinymatrixguide.com over streamable HTTP; 3 tools listed.
  name: Destiny Matrix Guide MCP Server
  slug: destiny-matrix-guide-mcp-server
modified: '2026-12-18'
name: Destiny Matrix Guide
nav: Providers
network: true
overview: 'Destiny Matrix Guide is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Numerology, Astrology, and Esoteric.


  Destiny Matrix Guide''s developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: Destiny Matrix Guide Plans Pricing
  plan_count: 3
  slug: destinymatrixguide-com-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 20.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Destiny Matrix Guide Domain Security
  slug: destinymatrixguide-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: destinymatrixguide-com
tags:
- Company
- MCP
- Numerology
- Astrology
- Esoteric
- Compatibility
- Read Only
website: https://destinymatrixguide.com/
---
