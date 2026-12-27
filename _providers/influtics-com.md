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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Influtics provides a REST API for tracking influencer campaigns, retrieving analytics, and managing videos across social platforms.
  name: Influtics API
  slug: influtics-api
- baseURL: https://api.influtics.com
  baseurl_source: declared
  description: Influtics API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Influtics API
  slug: influtics-com-api
artifact_total: 13
asyncapis:
- description: ''
  name: Influtics Com Webhooks
  slug: influtics-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/influtics-com/plans/influtics-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/influtics-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/influtics-com/rules/influtics-com-rules.yml
  title: ''
  type: Spectral
  url: rules/influtics-com-rules.yml
- group: design
  href: https://artifacts.apis.io/influtics-com/json-ld/influtics-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/influtics-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/influtics-com/vocabulary/influtics-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/influtics-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/influtics-com/asyncapi/influtics-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/influtics-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/influtics-com/data-model/influtics-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/influtics-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/influtics-com/authentication/influtics-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/influtics-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/influtics-com/conformance/influtics-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/influtics-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/influtics-com/llms/influtics-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/influtics-com-llms.txt
- group: other
  href: https://artifacts.apis.io/influtics-com/hosts/influtics-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/influtics-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/influtics-com/vendors/influtics-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/influtics-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/influtics-com/packages/influtics-com-packages.yml
  title: ''
  type: SDKs
  url: packages/influtics-com-packages.yml
- group: build
  href: https://artifacts.apis.io/influtics-com/packages/influtics-com-packages.yml
  title: ''
  type: Packages
  url: packages/influtics-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://influtics.com/integrations/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.influtics.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.influtics.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.influtics.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://docs.influtics.com/api-reference/
- group: commercial
  title: ''
  type: Pricing
  url: https://influtics.com/plans
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Influtics
- group: auth
  href: https://artifacts.apis.io/influtics-com/security/influtics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/influtics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.influtics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.influtics.com/
coverage:
  checked: '2026-12-25'
  detail: The provider's documentation is public but no OpenAPI or other machine‑readable contract could be retrieved; attempts at /openapi.json and /openapi.yaml returned 404 and the API root returned 401.
  evidence:
  - status: 404
    url: https://docs.influtics.com/openapi.json
  - status: 401
    url: https://api.influtics.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Influtics provides a platform for tracking, analyzing, and optimizing influencer marketing campaigns across multiple social media platforms. Marketers can ingest video data, retrieve performance analytics, and automate reporting via a REST API and an MCP server. The service offers integrations with popular tools and LLMs, transparent pricing plans, and a developer portal with full API documentation.
image: https://influtics.com/og-image-v2.png
json_schemas:
- name: GetV1TrendsSearchResponse
  property_count: 3
  slug: influtics-com-get-v1-trends-search-response
- name: GetV1VideosById77168374Dd2C496AB1Ae3D4944F48CcbResponse
  property_count: 14
  slug: influtics-com-get-v1-videos-by-id77168374-dd2-c496-ab1-ae3-d4944-f48-ccb-response
- name: GetV1VideosStatsResponse
  property_count: 14
  slug: influtics-com-get-v1-videos-stats-response
- name: PostV1VideosTrackRequest
  property_count: 1
  slug: influtics-com-post-v1-videos-track-request
- name: PostV1VideosTrackResponse
  property_count: 3
  slug: influtics-com-post-v1-videos-track-response
jsonld:
- class_count: 5
  name: Influtics Com Context
  property_count: 20
  slug: influtics-com-context
layout: provider
modified: '2026-12-25'
name: Influtics
nav: Providers
network: true
overview: 'Influtics is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Influencer Marketing, Campaign Tracking, Analytics, UGC, and Marketing Agencies.


  The Influtics catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Influtics'' developer surface includes authentication, support, API reference, pricing, documentation, and 18 more developer resources.'
plans:
- name: Influtics Plans Pricing
  plan_count: 4
  slug: influtics-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Influtics API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: influtics-com-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 38.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.72
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Influtics Authentication
  slug: influtics-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Influtics Domain Security
  slug: influtics-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: influtics-com
tags:
- Influencer Marketing
- Campaign Tracking
- Analytics
- UGC
- Marketing Agencies
- Integration
website: https://www.influtics.com/
---
