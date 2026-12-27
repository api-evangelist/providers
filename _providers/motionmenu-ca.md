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
- description: Programmatic access to Motion Menu patterns via the MCP endpoint. Provides tools list, pattern retrieval, and kits.
  name: Motion Menu MCP
  slug: motion-menu-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/motionmenu-ca/llms/motionmenu-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/motionmenu-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/motionmenu-ca/mcp/motionmenu-ca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/motionmenu-ca-mcp.yml
- group: other
  href: https://artifacts.apis.io/motionmenu-ca/hosts/motionmenu-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/motionmenu-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/motionmenu-ca/vendors/motionmenu-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/motionmenu-ca-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.motionmenu.ca/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.motionmenu.ca/patterns/onboarding-checklist-progress-ring
- group: auth
  href: https://artifacts.apis.io/motionmenu-ca/security/motionmenu-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motionmenu-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://motionmenu.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://www.motionmenu.ca/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.motionmenu.ca/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.motionmenu.ca/privacy
created: '2026-11-18'
description: Motion Menu provides a catalog of reusable UI motion patterns and components for web developers. Their platform offers over 500 numbered moves, a motion language, and support for React, Vue, Svelte, and vanilla TypeScript. Users can browse, copy, and integrate motion designs freely, with an open MCP endpoint for programmatic access. The service emphasizes free, open-source patterns and aims to simplify motion design implementation across frameworks.
image: https://www.motionmenu.ca/og-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.motionmenu.ca.
  name: Motion Menu MCP Server
  slug: motionmenu-ca-mcp-yml
modified: '2026-11-18'
name: Motion Menu
nav: Providers
network: true
overview: 'Motion Menu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Motion, UI, Design, Web, and Open Source.


  Motion Menu''s developer surface includes changelog, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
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
  name: Motion Menu Domain Security
  slug: motionmenu-ca-domain-security
  summary_line: TLSv1.3 · HSTS
slug: motionmenu-ca
tags:
- Motion
- UI
- Design
- Web
- Open Source
website: https://motionmenu.ca/
---
