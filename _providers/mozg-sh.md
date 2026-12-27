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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Mozg API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Mozg API
  slug: mozg-sh-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/mozg-sh/plans/mozg-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mozg-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mozg-sh/rules/mozg-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/mozg-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/mozg-sh/json-ld/mozg-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mozg-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/mozg-sh/vocabulary/mozg-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mozg-sh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mozg-sh/data-model/mozg-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mozg-sh-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mozg-sh/changelog/mozg-sh-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mozg-sh-changelog.yml
- group: auth
  href: https://artifacts.apis.io/mozg-sh/authentication/mozg-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mozg-sh-authentication.yml
- group: design
  href: https://artifacts.apis.io/mozg-sh/conformance/mozg-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mozg-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mozg-sh/llms/mozg-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mozg-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/mozg-sh/well-known/mozg-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mozg-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/mozg-sh/hosts/mozg-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mozg-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/mozg-sh/vendors/mozg-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mozg-sh-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://mozg.sh/b/mozg/expo-eas/notes/eas/webhooks
- group: auth
  title: ''
  type: Security
  url: https://mozg.sh/b/mozg/mcp-spec/notes/security
- group: start
  title: ''
  type: Login
  url: https://mozg.sh/sign-in
- group: auth
  href: https://artifacts.apis.io/mozg-sh/security/mozg-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mozg-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mozg.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://mozg.sh/b/mozg/bun/notes/guides
- group: docs
  title: ''
  type: APIReference
  url: https://mozg.sh/b/mozg/grafana/notes/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://mozg.sh/b/mozg/sveltekit/notes/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://mozg.sh/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mozg.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mozg.sh/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://mozg.sh/status
- group: operate
  title: ''
  type: Roadmap
  url: https://mozg.sh/roadmap
- group: operate
  title: ''
  type: ChangeLog
  url: https://mozg.sh/changelog
coverage:
  checked: '2026-11-18'
  detail: API reference pages are rendered HTML without a machine‑readable OpenAPI or AsyncAPI spec.
  evidence:
  - status: 200
    url: https://mozg.sh/b/mozg/grafana/notes/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Mozg is an open‑source, AI‑powered platform that lets users create, share, and monetize AI agents (brains). It offers a catalog of public brains, a marketplace, and tools for building custom agents, with a free tier and paid plans. The service includes documentation, pricing, roadmap, status page, and legal policies, all hosted at mozg.sh.
image: https://mozg.sh/brand/devto-cover.jpg
json_schemas:
- name: GetApiFrontendSettingsResponse
  property_count: 5
  slug: mozg-sh-get-api-frontend-settings-response
- name: PostApisDashboardGrafanaAppV1NamespacesNamespaceDashboardsRe
  property_count: 3
  slug: mozg-sh-post-apis-dashboard-grafana-app-v1-namespaces-namespace-dashboards-re
- name: PostApisPlaylistGrafanaAppV1NamespacesNamespacePlaylistsRequ
  property_count: 6
  slug: mozg-sh-post-apis-playlist-grafana-app-v1-namespaces-namespace-playlists-requ
- name: PutApisDashboardGrafanaAppV1NamespacesNamespaceDashboardsUid
  property_count: 4
  slug: mozg-sh-put-apis-dashboard-grafana-app-v1-namespaces-namespace-dashboards-uid
- name: PutApisDashboardGrafanaAppV1NamespacesNamespaceDashboardsUid2
  property_count: 5
  slug: mozg-sh-put-apis-dashboard-grafana-app-v1-namespaces-namespace-dashboards-uid2
- name: PutApisPlaylistGrafanaAppV1NamespacesNamespacePlaylistsNameR
  property_count: 7
  slug: mozg-sh-put-apis-playlist-grafana-app-v1-namespaces-namespace-playlists-name-r
jsonld:
- class_count: 23
  name: Mozg Sh Context
  property_count: 29
  slug: mozg-sh-context
layout: provider
modified: '2026-11-18'
name: Mozg
nav: Providers
network: true
overview: 'Mozg is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Platform, Open Source, and MCP.


  The Mozg catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mozg''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, and 20 more developer resources.'
plans:
- name: Mozg Plans Pricing
  plan_count: 2
  slug: mozg-sh-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Mozg API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: mozg-sh-rules
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 24.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.23
  coverage:
    artifact_dirs: 19
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Mozg Authentication
  slug: mozg-sh-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mozg Domain Security
  slug: mozg-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mozg-sh
tags:
- Company
- Artificial Intelligence
- Platform
- Open Source
- MCP
website: https://mozg.sh/
---
