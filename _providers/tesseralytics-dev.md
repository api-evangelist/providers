---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tessera Analytics Agentic Access
  operation_count: 7
  slug: tesseralytics-dev-agentic-access
  summary_line: 7 operations
api_count: 2
apis:
- baseURL: https://tesseralytics.dev/v1
  baseurl_source: declared
  description: Public data catalog and per-column data dictionary (no API key required).
  name: Tessera Analytics Catalog API
  slug: tesseralytics-dev-catalog-api
- baseURL: https://tesseralytics.dev/v1
  baseurl_source: declared
  description: Browse and download gold datasets (authenticated with an API key).
  name: Tessera Analytics Datasets API
  slug: tesseralytics-dev-datasets-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/tesseralytics-dev/capabilities/tesseralytics-dev-capability-edges.yml
  title: Tessera Analytics Business Capability Map
  type: CapabilityMap
  url: capabilities/tesseralytics-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tesseralytics-dev/agentic-access/tesseralytics-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tesseralytics-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tesseralytics-dev/plans/tesseralytics-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tesseralytics-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tesseralytics-dev/rules/tesseralytics-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/tesseralytics-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/tesseralytics-dev/json-ld/tesseralytics-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tesseralytics-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/tesseralytics-dev/vocabulary/tesseralytics-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tesseralytics-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tesseralytics-dev/data-model/tesseralytics-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tesseralytics-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/tesseralytics-dev/errors/tesseralytics-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tesseralytics-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tesseralytics-dev/conformance/tesseralytics-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tesseralytics-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tesseralytics-dev/llms/tesseralytics-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tesseralytics-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/tesseralytics-dev/well-known/tesseralytics-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tesseralytics-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/tesseralytics-dev/hosts/tesseralytics-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tesseralytics-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/tesseralytics-dev/vendors/tesseralytics-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tesseralytics-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/tesseralytics-dev/packages/tesseralytics-dev-packages.yml
  title: ''
  type: Packages
  url: packages/tesseralytics-dev-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://tesseralytics.dev/playground
- group: build
  title: ''
  type: SDKs
  url: https://tesseralytics.dev/sdks
- group: start
  title: ''
  type: Login
  url: https://tesseralytics.dev/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tesseralytics
- group: auth
  href: https://artifacts.apis.io/tesseralytics-dev/authentication/tesseralytics-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tesseralytics-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tesseralytics-dev/security/tesseralytics-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tesseralytics-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tesseralytics.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://tesseralytics.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://tesseralytics.dev/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tesseralytics.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tesseralytics.dev/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://tesseralytics.dev/api-docs
- group: operate
  title: ''
  type: FAQ
  url: https://tesseralytics.dev/faq
- group: operate
  title: ''
  type: Contact
  url: mailto:info@tesseralytics.dev
created: '2026-11-26'
description: Tessera Analytics provides clean, order‑flow‑enriched OHLCV, funding and positioning data for the Hyperliquid decentralized exchange. The data is available as Parquet files over a REST API, with free access for the trailing month and an MCP server for cross‑sectional queries. It serves every Hyperliquid market, including HIP‑3, delivering high‑quality market data for analytics and research.
image: https://tesseralytics.dev/og.png
json_schemas:
- name: BundleCatalogueResponse
  property_count: 2
  slug: tesseralytics-dev-bundle-catalogue-response
- name: CatalogResponse
  property_count: 2
  slug: tesseralytics-dev-catalog-response
- name: DatasetDoc
  property_count: 14
  slug: tesseralytics-dev-dataset-doc
- name: DatasetsResponse
  property_count: 2
  slug: tesseralytics-dev-datasets-response
- name: DownloadBody
  property_count: 0
  slug: tesseralytics-dev-download-body
- name: PartitionsResponse
  property_count: 3
  slug: tesseralytics-dev-partitions-response
jsonld:
- class_count: 19
  name: Tesseralytics Dev Context
  property_count: 55
  slug: tesseralytics-dev-context
layout: provider
modified: '2026-11-26'
name: Tessera Analytics
nav: Providers
network: true
overview: 'Tessera Analytics publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Catalog API and Datasets API. Tagged areas include Company, Data, Finance, Cryptocurrency, and Analytics.


  The Tessera Analytics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tessera Analytics'' developer surface includes sandbox, authentication, pricing, engineering blog, API reference, FAQ, and 22 more developer resources.'
plans:
- name: Tessera Analytics Plans Pricing
  plan_count: 2
  slug: tesseralytics-dev-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Tessera Analytics API Rules
  rule_count: 51
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 4
  slug: tesseralytics-dev-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 46.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.42
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 34.9
    discoverability: 83.9
    operational_transparency: 4.8
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Tessera Analytics Authentication
  slug: tesseralytics-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tessera Analytics Domain Security
  slug: tesseralytics-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tesseralytics-dev
tags:
- Company
- Data
- Finance
- Cryptocurrency
- Analytics
website: https://tesseralytics.dev/
---
