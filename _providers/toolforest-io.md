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
    pagination_ratio: paginated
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
  score: 34.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Toolforest provides a platform connecting AI assistants to apps and data via MCP connections, with toolkits for various services.
  name: Toolforest API
  slug: toolforest-api
- baseURL: https://mcp.toolforest.io
  baseurl_source: declared
  description: Toolforest API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Toolforest API
  slug: toolforest-io-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/toolforest-io/rules/toolforest-io-rules.yml
  title: ''
  type: Spectral
  url: rules/toolforest-io-rules.yml
- group: design
  href: https://artifacts.apis.io/toolforest-io/json-ld/toolforest-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/toolforest-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/toolforest-io/vocabulary/toolforest-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toolforest-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/toolforest-io/data-model/toolforest-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toolforest-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/toolforest-io/conformance/toolforest-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toolforest-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toolforest-io/well-known/toolforest-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toolforest-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/toolforest-io/hosts/toolforest-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toolforest-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/toolforest-io/vendors/toolforest-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toolforest-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/toolforest-io/packages/toolforest-io-packages.yml
  title: ''
  type: SDKs
  url: packages/toolforest-io-packages.yml
- group: build
  href: https://artifacts.apis.io/toolforest-io/packages/toolforest-io-packages.yml
  title: ''
  type: Packages
  url: packages/toolforest-io-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.toolforest.io/
- group: auth
  href: https://artifacts.apis.io/toolforest-io/security/toolforest-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolforest-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.toolforest.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.toolforest.io/docs
- group: company
  title: ''
  type: Blog
  url: https://www.toolforest.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.toolforest.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.toolforest.io/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://www.toolforest.io/pricing
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are placeholders with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.toolforest.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Toolforest provides a platform that connects AI assistants to users' apps and data via secure MCP connections. It offers a growing catalog of toolkits enabling assistants to interact with services like Gmail, Google Sheets, fitness trackers, and prediction markets, allowing users to automate tasks such as itinerary planning, data retrieval, and analysis across multiple accounts.
json_schemas:
- name: GetV1PagesIdMarkdownResponse
  property_count: 5
  slug: toolforest-io-get-v1-pages-id-markdown-response
- name: GetV1PagesPageidPropertiesPropertyidResponse
  property_count: 7
  slug: toolforest-io-get-v1-pages-pageid-properties-propertyid-response
- name: PatchV1PagesPageidMarkdownRequest
  property_count: 4
  slug: toolforest-io-patch-v1-pages-pageid-markdown-request
- name: PostV1CommentsRequest
  property_count: 3
  slug: toolforest-io-post-v1-comments-request
- name: PostV1DataSourcesDatasourceidQueryResponse
  property_count: 5
  slug: toolforest-io-post-v1-data-sources-datasourceid-query-response
- name: PostV1DatabasesRequest
  property_count: 4
  slug: toolforest-io-post-v1-databases-request
jsonld:
- class_count: 21
  name: Toolforest Io Context
  property_count: 40
  slug: toolforest-io-context
layout: provider
modified: '2026-11-26'
name: Toolforest
nav: Providers
network: true
overview: 'Toolforest is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Productivity, Integration, and Toolkits.


  The Toolforest catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Toolforest''s developer surface includes support, documentation, engineering blog, pricing, and 14 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Toolforest API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: toolforest-io-rules
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 23.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.63
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.6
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Toolforest Domain Security
  slug: toolforest-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: toolforest-io
tags:
- Artificial Intelligence
- Automation
- Productivity
- Integration
- Toolkits
- Company
website: https://www.toolforest.io/
---
