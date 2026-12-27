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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for NavVis MLX product, providing endpoints for setup, usage, maintenance, transport, specifications and troubleshooting.
  name: NavVis MLX API
  slug: navvis-mlx-api
- baseURL: https://apispecs.navvis.com
  baseurl_source: declared
  description: NavVis API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: NavVis API
  slug: navvis-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/navvis/rules/navvis-rules.yml
  title: ''
  type: Spectral
  url: rules/navvis-rules.yml
- group: design
  href: https://artifacts.apis.io/navvis/json-ld/navvis-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/navvis-context.jsonld
- group: design
  href: https://artifacts.apis.io/navvis/vocabulary/navvis-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/navvis-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/navvis/data-model/navvis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/navvis-data-model.yml
- group: operate
  href: https://artifacts.apis.io/navvis/changelog/navvis-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/navvis-changelog.yml
- group: auth
  href: https://artifacts.apis.io/navvis/security/navvis-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/navvis-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/navvis/conformance/navvis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/navvis-conformance.yml
- group: agent
  href: https://artifacts.apis.io/navvis/llms/navvis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/navvis-llms.txt
- group: auth
  href: https://artifacts.apis.io/navvis/well-known/navvis-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/navvis-security.txt
- group: agent
  href: https://artifacts.apis.io/navvis/well-known/navvis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/navvis-well-known.yml
- group: other
  href: https://artifacts.apis.io/navvis/hosts/navvis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/navvis-hosts.yml
- group: other
  href: https://artifacts.apis.io/navvis/vendors/navvis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/navvis-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.navvis.com/
- group: operate
  title: ''
  type: Support
  url: https://support.navvis.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.navvis.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.navvis.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.navvis.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.navvis.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://knowledge.navvis.com/docs/onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.navvis.com/
- group: auth
  href: https://artifacts.apis.io/navvis/security/navvis-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/navvis-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/navvis/security/navvis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/navvis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.navvis.com/
coverage:
  checked: '2026-12-16'
  detail: Docs are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://knowledge.navvis.com/docs/mlx
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: NavVis provides indoor spatial digital twin solutions, offering laser scanning hardware, software platforms, and cloud services to capture, process, and visualize real‑world environments for industries such as construction, manufacturing, and surveying. Their products include the VLX mobile mapping devices, the CLX high‑volume documentation system, and the IVION data processing suite, enabling users to create accurate 3D models and manage them throughout project lifecycles.
image: https://www.navvis.com/hubfs/Hero-test_CLX%203.jpeg
json_schemas:
- name: GetApiSiteSiteidJobsCollectionsJobcollectionidResponse
  property_count: 2
  slug: navvis-get-api-site-siteid-jobs-collections-jobcollectionid-response
- name: PostApiSiteSiteidPoisFilterRequest
  property_count: 1
  slug: navvis-post-api-site-siteid-pois-filter-request
- name: PostApiSiteSiteidSiteModelImportRequest
  property_count: 1
  slug: navvis-post-api-site-siteid-site-model-import-request
- name: PostApiSiteSiteidStorageDownloadPrefixSignedUrlRequest
  property_count: 1
  slug: navvis-post-api-site-siteid-storage-download-prefix-signed-url-request
- name: PostApiSiteSiteidStorageDownloadPrefixSignedUrlResponse
  property_count: 1
  slug: navvis-post-api-site-siteid-storage-download-prefix-signed-url-response
- name: PostApiSiteSiteidStorageDownloadSignedUrlRequest
  property_count: 1
  slug: navvis-post-api-site-siteid-storage-download-signed-url-request
jsonld:
- class_count: 11
  name: Navvis Context
  property_count: 10
  slug: navvis-context
layout: provider
modified: '2026-12-16'
name: NavVis
nav: Providers
network: true
overview: 'NavVis is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Indoor Mapping, Digital Twin, 3D Scanning, and Construction.


  The NavVis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NavVis'' developer surface includes changelog, support, pricing, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: NavVis API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: navvis-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    base: 32.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.05
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.1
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
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NavVis Domain Security
  slug: navvis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NavVis Vulnerability Disclosure
  slug: navvis-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: navvis
tags:
- Company
- Indoor Mapping
- Digital Twin
- 3D Scanning
- Construction
website: https://www.navvis.com/
---
