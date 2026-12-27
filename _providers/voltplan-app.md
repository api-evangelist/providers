---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 1
  name: VoltPlan Agentic Access
  operation_count: 83
  slug: voltplan-app-agentic-access
  summary_line: 83 operations · 35 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://voltplan.app
  baseurl_source: declared
  description: 'Public account and list sign-up endpoints used by the web app: stepped-login email lookup, email verification, newsletter subscribe/unsubscribe, app tester sign-up and app waitlist. None of them requi'
  name: VoltPlan Account API
  slug: voltplan-app-account-api
- baseURL: https://voltplan.app
  baseurl_source: declared
  description: 'Admin-only affiliate operations behind /admin/affiliate-ops and /admin/experiments: affiliate click statistics and heatmap, per-country affiliate_links maintenance, LLM link suggestions, curated BOM p'
  name: VoltPlan Admin Affiliate API
  slug: voltplan-app-admin-affiliate-api
- baseURL: https://voltplan.app
  baseurl_source: declared
  description: 'Admin-only catalog tooling behind /admin: review and delete user-submitted custom components, extract component data from product pages with an LLM, save extracted components to the catalog, and look '
  name: VoltPlan Admin Catalog Tools API
  slug: voltplan-app-admin-catalog-tools-api
- baseURL: https://voltplan.app
  baseurl_source: declared
  description: 'Admin-only management of the `components` catalogue behind /admin/components and /admin/publishing: read, edit, publish and delete a component, click statistics, product gallery, AI research and batch'
  name: VoltPlan Admin Components API
  slug: voltplan-app-admin-components-api
- baseURL: https://voltplan.app
  baseurl_source: declared
  description: Public component catalog reads (calculator component lists, published-component search, spec-based product matching), curated BOM shopping-list products, and component reviews. Reads are public; revie
  name: VoltPlan Catalog API
  slug: voltplan-app-catalog-api
- baseURL: https://voltplan.app
  baseurl_source: declared
  description: Server-side rendering of wiring diagrams and multi-diagram projects (SVG/PNG), a shopping list (bill of materials) for a diagram, plus AI-assisted spec estimators for loads and chargers backed by Open
  name: VoltPlan Generators API
  slug: voltplan-app-generators-api
- baseURL: https://voltplan.app
  baseurl_source: declared
  description: 'Wiring-diagram MCP server (Model Context Protocol over Streamable HTTP): diagram generation and electrical calculations. No authentication.'
  name: VoltPlan MCP API
  slug: voltplan-app-mcp-api
- baseURL: https://voltplan.app
  baseurl_source: declared
  description: 'Operational, feed and meta endpoints: liveness and health probes, region detection diagnostics, IndexNow submission, the RSS feed, the LLM full-text export and this OpenAPI document.'
  name: VoltPlan Ops API
  slug: voltplan-app-ops-api
- baseURL: https://voltplan.app
  baseurl_source: declared
  description: Tracked outbound redirects to Amazon or merchant pages and affiliate click tracking. No authentication. Lookups (`components`, `affiliate_links`, `bom_products`) use an unauthenticated PocketBase clie
  name: VoltPlan Redirects API
  slug: voltplan-app-redirects-api
- baseURL: https://voltplan.app
  baseurl_source: declared
  description: Diagram sharing through share tokens stored on PocketBase `wireframe_states` records, wireframe preview images, and conversion of PocketBase component images to data URLs. No authentication.
  name: VoltPlan Sharing API
  slug: voltplan-app-sharing-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/voltplan-app/capabilities/voltplan-app-capability-edges.yml
  title: VoltPlan Business Capability Map
  type: CapabilityMap
  url: capabilities/voltplan-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/voltplan-app/agentic-access/voltplan-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voltplan-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/voltplan-app/rules/voltplan-app-rules.yml
  title: ''
  type: Spectral
  url: rules/voltplan-app-rules.yml
- group: design
  href: https://artifacts.apis.io/voltplan-app/json-ld/voltplan-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/voltplan-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/voltplan-app/vocabulary/voltplan-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voltplan-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/voltplan-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/voltplan-app/data-model/voltplan-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voltplan-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/voltplan-app/errors/voltplan-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voltplan-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voltplan-app/conformance/voltplan-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voltplan-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/voltplan-app/llms/voltplan-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voltplan-app-llms.txt
- group: other
  href: https://artifacts.apis.io/voltplan-app/hosts/voltplan-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voltplan-app-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://voltplan.app/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://voltplan.app/changelog
- group: auth
  href: https://artifacts.apis.io/voltplan-app/authentication/voltplan-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voltplan-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/voltplan-app/security/voltplan-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voltplan-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voltplan.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://voltplan.app/developers
- group: docs
  title: ''
  type: Documentation
  url: https://voltplan.app/developers
- group: docs
  title: ''
  type: APIReference
  url: https://voltplan.app/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://voltplan.app/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/YUZU-Hub
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voltplan.app/privacy
created: '2026-11-28'
description: VoltPlan provides a free, browser‑based tool that simplifies designing 12 V, 24 V, and 48 V electrical systems for RVs, camper vans, boats, and off‑grid cabins. Users can select a template, add components from a built‑in library, and the app automatically calculates wire sizes, fuse ratings, and solar panel configurations, generating a complete wiring diagram ready for export. The service runs entirely in the browser, requires no account, and offers companion mobile apps for iOS and Android to perform cable‑sizing calculations on the go.
image: https://voltplan.app/og-image.png
json_schemas:
- name: AdminAffiliateImpactDashboard
  property_count: 9
  slug: voltplan-app-admin-affiliate-impact-dashboard
- name: AdminCatalogExtractedComponent
  property_count: 20
  slug: voltplan-app-admin-catalog-extracted-component
- name: AdminCatalogSaveComponentRequest
  property_count: 20
  slug: voltplan-app-admin-catalog-save-component-request
- name: AdminComponentPatch
  property_count: 39
  slug: voltplan-app-admin-component-patch
- name: AdminComponentStats
  property_count: 8
  slug: voltplan-app-admin-component-stats
- name: BomProduct
  property_count: 12
  slug: voltplan-app-bom-product
jsonld:
- class_count: 120
  name: Voltplan App Context
  property_count: 242
  slug: voltplan-app-context
layout: provider
modified: '2026-11-28'
name: VoltPlan
nav: Providers
network: true
overview: 'VoltPlan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Admin Affiliate API, Admin Catalog Tools API, and 7 more. Tagged areas include Company, Electrical, RV, Boat, and Off-Grid.


  The VoltPlan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VoltPlan''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, and 17 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: VoltPlan API Rules
  rule_count: 68
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 18
  slug: voltplan-app-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 13.2
      score: 13.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 40.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.33
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 73.2
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: VoltPlan Authentication
  slug: voltplan-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: VoltPlan Domain Security
  slug: voltplan-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: voltplan-app-share-diagram
  slug: voltplan-app-share-diagram
  url: https://artifacts.apis.io/voltplan-app/skills/voltplan-app-share-diagram.md
slug: voltplan-app
tags:
- Company
- Electrical
- RV
- Boat
- Off-Grid
- Wiring
website: https://voltplan.app/
---
