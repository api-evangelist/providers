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
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides REST endpoints for OTA updates, plugin integration, and CLI operations as documented in the OtaKit Docs.
  name: OtaKit REST API
  slug: otakit-rest-api
- baseURL: https://console.otakit.app
  baseurl_source: declared
  description: 'OtaKit API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: OtaKit API
  slug: otakit-app-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/otakit-app/capabilities/otakit-app-capability-edges.yml
  title: OtaKit Business Capability Map
  type: CapabilityMap
  url: capabilities/otakit-app-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/otakit-app/rules/otakit-app-rules.yml
  title: ''
  type: Spectral
  url: rules/otakit-app-rules.yml
- group: design
  href: https://artifacts.apis.io/otakit-app/json-ld/otakit-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/otakit-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/otakit-app/vocabulary/otakit-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/otakit-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/otakit-app/data-model/otakit-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/otakit-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/otakit-app/conformance/otakit-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/otakit-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/otakit-app/llms/otakit-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/otakit-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/otakit-app/well-known/otakit-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/otakit-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/otakit-app/hosts/otakit-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/otakit-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/otakit-app/vendors/otakit-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/otakit-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.otakit.app/terms
- group: operate
  title: ''
  type: Support
  url: https://www.otakit.app/support
- group: start
  title: ''
  type: Login
  url: https://console.otakit.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.otakit.app/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.otakit.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.otakit.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.otakit.app/docs/setup
- group: auth
  href: https://artifacts.apis.io/otakit-app/security/otakit-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/otakit-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://otakit.app/
coverage:
  checked: '2026-11-20'
  detail: Docs are publicly accessible but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec is published.
  evidence:
  - status: 200
    url: https://www.otakit.app/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: OtaKit offers over‑the‑air (OTA) update services for Capacitor applications, enabling developers to push new web bundles directly to installed apps without app‑store review. The platform includes a CLI, dashboard, and API for managing releases, rollouts, and rollbacks, and supports delta updates, channel‑based releases, and secure signed manifests.
image: https://www.otakit.app/opengraph-image?3c5af51da4696737
json_schemas:
- name: GetApiV1AppsAppidBundlesBundleidDiffResponse
  property_count: 11
  slug: otakit-app-get-api-v1-apps-appid-bundles-bundleid-diff-response
- name: GetApiV1AppsAppidPreviewsResponse
  property_count: 9
  slug: otakit-app-get-api-v1-apps-appid-previews-response
- name: GetApiV1AppsAppidReleasesReleaseidTimeseriesResponse
  property_count: 9
  slug: otakit-app-get-api-v1-apps-appid-releases-releaseid-timeseries-response
- name: PostApiV1AppsAppIdPushCampaignsRequest
  property_count: 2
  slug: otakit-app-post-api-v1-apps-app-id-push-campaigns-request
- name: PostApiV1AppsAppidBundlesBundleidPreviewsResponse
  property_count: 9
  slug: otakit-app-post-api-v1-apps-appid-bundles-bundleid-previews-response
- name: PostApiV1AppsAppidBundlesInitiateRequest
  property_count: 4
  slug: otakit-app-post-api-v1-apps-appid-bundles-initiate-request
jsonld:
- class_count: 23
  name: Otakit App Context
  property_count: 62
  slug: otakit-app-context
layout: provider
modified: '2026-11-20'
name: OtaKit
nav: Providers
network: true
overview: 'OtaKit is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include OTA Updates, Capacitor, Over‑the‑air, and App updates.


  The OtaKit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OtaKit''s developer surface includes support, documentation, changelog, engineering blog, getting-started guide, and 14 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: OtaKit API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 2
  slug: otakit-app-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 15.1
      score: 13.9
      weight: 0.15
    base: 26.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.48
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 26.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OtaKit Domain Security
  slug: otakit-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: otakit-app
tags:
- OTA Updates
- Capacitor
- Over‑the‑air
- App updates
website: https://otakit.app/
---
