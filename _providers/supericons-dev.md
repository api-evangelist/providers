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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for searching and retrieving SVG icons via the MCP server.
  name: Supericons API
  slug: supericons-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/supericons-dev/llms/supericons-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supericons-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/supericons-dev/hosts/supericons-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/supericons-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/supericons-dev/vendors/supericons-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/supericons-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/supericons-dev/packages/supericons-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/supericons-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/supericons-dev/packages/supericons-dev-packages.yml
  title: ''
  type: Packages
  url: packages/supericons-dev-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/curlymolelabs
- group: auth
  href: https://artifacts.apis.io/supericons-dev/security/supericons-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supericons-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supericons.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://supericons.dev/?view=docs
- group: commercial
  title: ''
  type: Pricing
  url: https://supericons.dev/
- group: operate
  title: ''
  type: Contact
  url: https://supericons.dev/
created: '2026-11-26'
description: Supericons provides a curated collection of over 20,000 SVG icons across multiple libraries, including Material Symbols, Lucide, Tabler, and Simple Icons. Designed for designers, developers, and AI coding agents, the platform offers search by meaning, use case, or visual appearance, with tools for customization, export, and integration via MCP. It aims to accelerate UI development and streamline icon management for web and app projects.
image: https://supericons.dev/og-image.png
layout: provider
modified: '2026-11-26'
name: Supericons
nav: Providers
network: true
overview: 'Supericons is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Icons, Design, Developer Tools, and Artificial Intelligence.


  Supericons'' developer surface includes documentation, pricing, and 9 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 8.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.5
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 6.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Supericons Domain Security
  slug: supericons-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: supericons-dev
tags:
- Company
- Icons
- Design
- Developer Tools
- Artificial Intelligence
website: https://supericons.dev/
---
