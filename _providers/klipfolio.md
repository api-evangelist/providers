---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Klipfolio Dashboard API provides REST endpoints for managing clients, dashboards, data sources and other assets.
  name: Klipfolio API
  slug: klipfolio-api-2
- baseURL: https://app.klipfolio.com
  baseurl_source: declared
  description: Klipfolio API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-05); not the provider's own document.
  name: Klipfolio API
  slug: klipfolio-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/klipfolio/plans/klipfolio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klipfolio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/klipfolio/rules/klipfolio-rules.yml
  title: ''
  type: Spectral
  url: rules/klipfolio-rules.yml
- group: design
  href: https://artifacts.apis.io/klipfolio/json-ld/klipfolio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/klipfolio-context.jsonld
- group: design
  href: https://artifacts.apis.io/klipfolio/vocabulary/klipfolio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/klipfolio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/klipfolio/data-model/klipfolio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/klipfolio-data-model.yml
- group: design
  href: https://artifacts.apis.io/klipfolio/conventions/klipfolio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/klipfolio-conventions.yml
- group: auth
  href: https://artifacts.apis.io/klipfolio/authentication/klipfolio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/klipfolio-authentication.yml
- group: design
  href: https://artifacts.apis.io/klipfolio/lifecycle/klipfolio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/klipfolio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/klipfolio/conformance/klipfolio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klipfolio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/klipfolio/llms/klipfolio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klipfolio-llms.txt
- group: agent
  href: https://artifacts.apis.io/klipfolio/mcp/klipfolio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/klipfolio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/klipfolio/well-known/klipfolio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klipfolio-well-known.yml
- group: other
  href: https://artifacts.apis.io/klipfolio/hosts/klipfolio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/klipfolio-hosts.yml
- group: other
  href: https://artifacts.apis.io/klipfolio/vendors/klipfolio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/klipfolio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.klipfolio.com/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.klipfolio.com
- group: auth
  title: ''
  type: Security
  url: https://www.klipfolio.com/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.klipfolio.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.klipfolio.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.klipfolio.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.klipfolio.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.klipfolio.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.klipfolio.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.klipfolio.com/reference/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.klipfolio.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Klipfolio
- group: auth
  href: https://artifacts.apis.io/klipfolio/security/klipfolio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klipfolio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.klipfolio.com
coverage:
  checked: '2026-12-05'
  detail: Documentation provides API details but no machine‑readable OpenAPI or other contract was found.
  evidence:
  - status: 200
    url: https://apidocs.klipfolio.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Klipfolio provides a cloud‑based business dashboard platform that enables users to connect, visualize, and share data from a wide range of sources. Founded in Canada, the service offers customizable dashboards, real‑time metrics, and AI‑driven insights to help teams monitor performance, track KPIs, and make data‑driven decisions. The platform supports integrations with popular services, offers a developer API for automation, and serves enterprises and SMBs across industries.
image: https://images.klipfolio.com/website/public/59638e9e-3961-45d0-a1d1-f61134b7c8df/public
json_schemas:
- name: GetApi1KlipsKlipidResponse
  property_count: 9
  slug: klipfolio-get-api1-klips-klipid-response
- name: GetApi1TabsFedcba9876543210Fedcba9876543210Response
  property_count: 11
  slug: klipfolio-get-api1-tabs-fedcba9876543210-fedcba9876543210-response
- name: GetApi10KlipsIdResponse
  property_count: 9
  slug: klipfolio-get-api10-klips-id-response
- name: GetApi10TabsIdResponse
  property_count: 13
  slug: klipfolio-get-api10-tabs-id-response
- name: GetKlipsIdResponse
  property_count: 13
  slug: klipfolio-get-klips-id-response
- name: GetTabsIdResponse
  property_count: 11
  slug: klipfolio-get-tabs-id-response
jsonld:
- class_count: 37
  name: Klipfolio Context
  property_count: 22
  slug: klipfolio-context
layout: provider
mcp_servers:
- description: Remote MCP server at apidocs.klipfolio.com.
  name: Klipfolio MCP Server
  slug: klipfolio-mcp-yml
modified: '2026-12-05'
name: Klipfolio
nav: Providers
network: true
overview: 'Klipfolio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Business Intelligence, Data Visualization, Dashboards, Cloud Saas, and Analytics.


  The Klipfolio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Klipfolio''s developer surface includes authentication, support, pricing, changelog, engineering blog, API reference, getting-started guide, and 21 more developer resources.'
plans:
- name: Klipfolio Plans Pricing
  plan_count: 4
  slug: klipfolio-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Klipfolio API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: klipfolio-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 43.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.9
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klipfolio/klipfolio-2026-12-08T223019.png
security:
- kind: authentication
  name: Klipfolio Authentication
  slug: klipfolio-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Klipfolio Domain Security
  slug: klipfolio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: klipfolio
tags:
- Business Intelligence
- Data Visualization
- Dashboards
- Cloud Saas
- Analytics
website: https://www.klipfolio.com
---
