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
  band: agent-ready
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Laravilt admin panel framework
  name: Laravilt API
  slug: laravilt-api
- description: 'Laravilt API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-14); not the provider''s own document.'
  name: Laravilt API
  slug: laravilt-com-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/laravilt-com/rules/laravilt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/laravilt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/laravilt-com/vocabulary/laravilt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/laravilt-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/laravilt-com/conventions/laravilt-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/laravilt-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/laravilt-com/conformance/laravilt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/laravilt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/laravilt-com/llms/laravilt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/laravilt-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/laravilt-com/mcp/laravilt-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/laravilt-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/laravilt-com/well-known/laravilt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/laravilt-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/laravilt-com/hosts/laravilt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/laravilt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/laravilt-com/vendors/laravilt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/laravilt-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/laravilt-com/security/laravilt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laravilt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://laravilt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://laravilt.com/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://laravilt.com/en/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://laravilt.com/en/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://laravilt.com/en/contact
- group: company
  title: ''
  type: Blog
  url: https://laravilt.com/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/laravilt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://laravilt.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://laravilt.com/en/privacy
coverage:
  checked: '2026-11-14'
  detail: Documentation is HTML without any OpenAPI, AsyncAPI, GraphQL schema, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://laravilt.com/en/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Laravilt provides an open‑source admin panel framework for Laravel, built with Inertia.js and supporting both Vue 3 and React 19. It offers a modular plugin system, AI‑assisted scaffolding, and extensive form, table, and action components. The platform is MIT‑licensed, maintained by Fady Mondy in Cairo, Egypt, and integrates with popular Laravel tools, delivering a modern, extensible admin experience.
image: https://laravilt.com/brand/og.png?v=132dv1d
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.laravilt.com.
  name: Laravilt MCP Server
  slug: laravilt-com-mcp-yml
modified: '2026-11-14'
name: Laravilt
nav: Providers
network: true
overview: 'Laravilt is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Admin Panel, Laravel, Open Source, and PHP.


  The Laravilt catalog on APIs.io includes 1 Spectral governance ruleset.


  Laravilt''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 14 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Laravilt API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: laravilt-com-rules
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 22.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.69
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/laravilt-com/laravilt-com-2026-12-08T223939.png
security:
- kind: domain-security
  name: Laravilt Domain Security
  slug: laravilt-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: laravilt-com
tags:
- Company
- Admin Panel
- Laravel
- Open Source
- PHP
website: https://laravilt.com/
---
