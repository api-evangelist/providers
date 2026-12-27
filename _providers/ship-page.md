---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: ship-page Agentic Access
  operation_count: 48
  slug: ship-page-agentic-access
  summary_line: 48 operations · 29 acting
api_count: 1
apis:
- baseURL: https://ship.page
  baseurl_source: declared
  description: The Billing API from ship-page — 3 operation(s) for billing.
  name: ship-page Billing API
  slug: ship-page-billing-api
- baseURL: https://ship.page
  baseurl_source: declared
  description: The Config API from ship-page — 1 operation(s) for config.
  name: ship-page Config API
  slug: ship-page-config-api
- baseURL: https://ship.page
  baseurl_source: declared
  description: The Deploy API from ship-page — 2 operation(s) for deploy.
  name: ship-page Deploy API
  slug: ship-page-deploy-api
- baseURL: https://ship.page
  baseurl_source: declared
  description: The Domains API from ship-page — 3 operation(s) for domains.
  name: ship-page Domains API
  slug: ship-page-domains-api
- baseURL: https://ship.page
  baseurl_source: declared
  description: The Drops API from ship-page — 24 operation(s) for drops.
  name: ship-page Drops API
  slug: ship-page-drops-api
- baseURL: https://ship.page
  baseurl_source: declared
  description: The Keys API from ship-page — 1 operation(s) for keys.
  name: ship-page Keys API
  slug: ship-page-keys-api
- baseURL: https://ship.page
  baseurl_source: declared
  description: The Links API from ship-page — 3 operation(s) for links.
  name: ship-page Links API
  slug: ship-page-links-api
- baseURL: https://ship.page
  baseurl_source: declared
  description: The Mcp API from ship-page — 1 operation(s) for mcp.
  name: ship-page MCP API
  slug: ship-page-mcp-api
- baseURL: https://ship.page
  baseurl_source: declared
  description: The Ship API from ship-page — 1 operation(s) for ship.
  name: ship-page Ship API
  slug: ship-page-ship-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/ship-page/capabilities/ship-page-capability-edges.yml
  title: ship-page Business Capability Map
  type: CapabilityMap
  url: capabilities/ship-page-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ship-page/agentic-access/ship-page-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ship-page-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ship-page/plans/ship-page-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ship-page-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ship-page/rules/ship-page-rules.yml
  title: ''
  type: Spectral
  url: rules/ship-page-rules.yml
- group: design
  href: https://artifacts.apis.io/ship-page/json-ld/ship-page-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ship-page-context.jsonld
- group: design
  href: https://artifacts.apis.io/ship-page/vocabulary/ship-page-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ship-page-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ship-page/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ship-page/data-model/ship-page-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ship-page-data-model.yml
- group: design
  href: https://artifacts.apis.io/ship-page/conventions/ship-page-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ship-page-conventions.yml
- group: design
  href: https://artifacts.apis.io/ship-page/conventions/ship-page-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ship-page-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ship-page/authentication/ship-page-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ship-page-authentication.yml
- group: design
  href: https://artifacts.apis.io/ship-page/errors/ship-page-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ship-page-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ship-page/conformance/ship-page-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ship-page-conformance.yml
- group: build
  href: https://artifacts.apis.io/ship-page/mcp/ship-page-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ship-page-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ship-page/mcp/ship-page-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ship-page-mcp.yml
- group: other
  href: https://artifacts.apis.io/ship-page/hosts/ship-page-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ship-page-hosts.yml
- group: other
  href: https://artifacts.apis.io/ship-page/vendors/ship-page-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ship-page-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ship.page/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ship.page/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ship.page/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://ship.page/docs
- group: company
  title: ''
  type: Blog
  url: https://ship.page/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://ship.page/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/ship-page/security/ship-page-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ship-page-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ship.page/
created: '2026-11-24'
description: 'ship-page is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://ship.page/img/og-default.png
json_schemas:
- name: CustomDomain
  property_count: 21
  slug: ship-page-custom-domain
- name: DeployResponse
  property_count: 14
  slug: ship-page-deploy-response
- name: DropDetail
  property_count: 17
  slug: ship-page-drop-detail
- name: Drop
  property_count: 11
  slug: ship-page-drop
- name: EditorTree
  property_count: 7
  slug: ship-page-editor-tree
- name: FormResponse
  property_count: 12
  slug: ship-page-form-response
jsonld:
- class_count: 28
  name: Ship Page Context
  property_count: 96
  slug: ship-page-context
layout: provider
mcp_servers:
- description: Remote MCP server at ship.page.
  name: ship-page MCP Server
  slug: ship-page-mcp-yml
modified: '2026-11-24'
name: ship-page
nav: Providers
network: true
overview: 'ship-page publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Billing API, Config API, Deploy API, and 6 more. Tagged areas include Static Hosting, HTML Hosting, API Deploy, and Pro Plan.


  The ship-page catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ship-page''s developer surface includes authentication, pricing, documentation, engineering blog, getting-started guide, and 20 more developer resources.'
plans:
- name: ship-page Plans Pricing
  plan_count: 2
  slug: ship-page-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: ship-page API Rules
  rule_count: 56
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 11
  slug: ship-page-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.79
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 36.6
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ship-page Authentication
  slug: ship-page-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ship-page Domain Security
  slug: ship-page-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: ship-page-deploy-and-append
  slug: ship-page-deploy-and-append
  url: https://artifacts.apis.io/ship-page/skills/ship-page-deploy-and-append.md
slug: ship-page
tags:
- Static Hosting
- HTML Hosting
- API Deploy
- Pro Plan
website: https://ship.page/
---
