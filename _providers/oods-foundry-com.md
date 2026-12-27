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
  band: agent-aware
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/oods-foundry-com/llms/oods-foundry-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oods-foundry-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/oods-foundry-com/mcp/oods-foundry-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oods-foundry-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oods-foundry-com/well-known/oods-foundry-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oods-foundry-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oods-foundry-com/hosts/oods-foundry-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oods-foundry-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/oods-foundry-com/vendors/oods-foundry-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oods-foundry-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/oods-foundry-com/packages/oods-foundry-com-packages.yml
  title: ''
  type: SDKs
  url: packages/oods-foundry-com-packages.yml
- group: build
  href: https://artifacts.apis.io/oods-foundry-com/packages/oods-foundry-com-packages.yml
  title: ''
  type: Packages
  url: packages/oods-foundry-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oods-foundry.com/terms
- group: start
  title: ''
  type: Sandbox
  url: https://oods-foundry.com/charts/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oods-foundry.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://oods-foundry.com/objects/media
- group: docs
  title: ''
  type: Documentation
  url: https://oods-foundry.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://oods-foundry.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://oods-foundry.com/guides/quickstart
- group: auth
  href: https://artifacts.apis.io/oods-foundry-com/security/oods-foundry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oods-foundry-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oods-foundry.com/
coverage:
  checked: '2026-11-20'
  detail: Provider's website offers documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or MCP spec is publicly available.
  evidence:
  - status: 404
    url: https://oods-foundry.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: OODS Foundry provides an object‑oriented design system that extends existing UI frameworks. It ships a library of business objects, traits, and components for React and Vue, enabling developers to generate full‑screen applications from schema files. The platform supports integration with databases, GraphQL, OpenAPI, and OData, and offers tools for customization, theming, and deployment. OODS Foundry is an open‑source product from aquex.ai, licensed under Apache‑2.0, and aims to accelerate UI development for complex business domains.
image: https://oods-foundry.com/og-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at oods-foundry.com.
  name: OODS Foundry MCP Server
  slug: oods-foundry-com-mcp-yml
modified: '2026-11-19'
name: OODS Foundry
nav: Providers
network: true
overview: 'OODS Foundry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design Systems, UI, Open Source, and JavaScript.


  OODS Foundry''s developer surface includes sandbox, documentation, changelog, getting-started guide, and 12 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 60.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.4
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
  name: OODS Foundry Domain Security
  slug: oods-foundry-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oods-foundry-com
tags:
- Company
- Design Systems
- UI
- Open Source
- JavaScript
- React
- Vue
website: https://oods-foundry.com/
---
