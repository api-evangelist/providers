---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: platform
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Infyicon API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Infyicon API
  slug: infyicon-com-api
artifact_total: 8
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infyicon.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infyicon.com/privacy
- group: commercial
  href: https://artifacts.apis.io/infyicon-com/plans/infyicon-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infyicon-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/infyicon-com/rules/infyicon-com-rules.yml
  title: ''
  type: Spectral
  url: rules/infyicon-com-rules.yml
- group: design
  href: https://artifacts.apis.io/infyicon-com/json-ld/infyicon-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/infyicon-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/infyicon-com/vocabulary/infyicon-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infyicon-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/infyicon-com/data-model/infyicon-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infyicon-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/infyicon-com/conformance/infyicon-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infyicon-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infyicon-com/llms/infyicon-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infyicon-com-llms.txt
- group: other
  href: https://artifacts.apis.io/infyicon-com/a2a/infyicon-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/infyicon-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/infyicon-com/mcp/infyicon-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/infyicon-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/infyicon-com/well-known/infyicon-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infyicon-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/infyicon-com/hosts/infyicon-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infyicon-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/infyicon-com/vendors/infyicon-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infyicon-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://infyicon.com/free-icons/help
- group: auth
  title: ''
  type: Security
  url: https://infyicon.com/free-icons/security
- group: company
  title: ''
  type: Newsroom
  url: https://infyicon.com/free-icons/news
- group: start
  title: ''
  type: Login
  url: https://infyicon.com/free-icons/login
- group: other
  title: ''
  type: Leadership
  url: https://infyicon.com/free-icons/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://infyicon.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://infyicon.com/changelog
- group: auth
  href: https://artifacts.apis.io/infyicon-com/security/infyicon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infyicon-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infyicon.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://infyicon.com/pricing
- group: commercial
  title: ''
  type: License
  url: https://infyicon.com/license
coverage:
  checked: '2026-11-12'
  detail: Infyicon provides free icons via website and Google Workspace Marketplace but offers no public developer API.
  evidence:
  - status: 200
    url: https://infyicon.com
  reason: no-developer-program
  state: none
created: '2026-11-12'
description: Infyicon provides a massive library of free vector icons in SVG and PNG formats, accessible via its website and Google Workspace Marketplace integration. Users can browse, download, and embed icons across categories such as finance, healthcare, food, and technology. The service offers free commercial use with attribution and includes tools for SVG to PNG conversion, image resizing, and background removal. Infyicon aims to simplify visual design for creators and businesses.
json_schemas:
- name: GetApiCatsResponse
  property_count: 1
  slug: infyicon-com-get-api-cats-response
- name: GetApiListResponse
  property_count: 3
  slug: infyicon-com-get-api-list-response
jsonld:
- class_count: 2
  name: Infyicon Com Context
  property_count: 4
  slug: infyicon-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at infyicon.com.
  name: Infyicon MCP Server
  slug: infyicon-com-mcp-yml
modified: '2026-11-12'
name: Infyicon
nav: Providers
network: true
overview: 'Infyicon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Icons, Vectors, Design, Google Workspace, and Figma.


  The Infyicon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Infyicon''s developer surface includes support, changelog, pricing, and 22 more developer resources.'
plans:
- name: Infyicon Plans Pricing
  plan_count: 3
  slug: infyicon-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Infyicon API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: infyicon-com-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 35.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 21.1
    developer_ergonomics: 14.0
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infyicon-com/infyicon-com-2026-12-08T220539.png
security:
- kind: domain-security
  name: Infyicon Domain Security
  slug: infyicon-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: infyicon-com
tags:
- Icons
- Vectors
- Design
- Google Workspace
- Figma
- Desktop App
- Free icons
website: https://infyicon.com/
---
