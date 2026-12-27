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
    mcp_registry_listing: listed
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for managing reviews, inbox, and white‑label reporting.
  name: ReputeMap API
  slug: reputemap-api
- baseURL: https://api.reputemap.com
  baseurl_source: declared
  description: 'ReputeMap API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: ReputeMap API
  slug: reputemap-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/reputemap-com/capabilities/reputemap-com-capability-edges.yml
  title: ReputeMap Business Capability Map
  type: CapabilityMap
  url: capabilities/reputemap-com-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reputemap.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reputemap.com/privacy
- group: commercial
  href: https://artifacts.apis.io/reputemap-com/plans/reputemap-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reputemap-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reputemap-com/rules/reputemap-com-rules.yml
  title: ''
  type: Spectral
  url: rules/reputemap-com-rules.yml
- group: design
  href: https://artifacts.apis.io/reputemap-com/json-ld/reputemap-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reputemap-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/reputemap-com/vocabulary/reputemap-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reputemap-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/reputemap-com/data-model/reputemap-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reputemap-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/reputemap-com/authentication/reputemap-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reputemap-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/reputemap-com/conformance/reputemap-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reputemap-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reputemap-com/llms/reputemap-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reputemap-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/reputemap-com/mcp/reputemap-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reputemap-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reputemap-com/well-known/reputemap-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reputemap-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/reputemap-com/hosts/reputemap-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reputemap-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://app.reputemap.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reputemap-com
- group: operate
  title: ''
  type: ChangeLog
  url: https://reputemap.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://reputemap.com/docs/mcp
- group: auth
  href: https://artifacts.apis.io/reputemap-com/security/reputemap-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reputemap-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reputemap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://reputemap.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://reputemap.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://reputemap.com/pricing
coverage:
  checked: '2026-11-23'
  detail: API reference page is a JavaScript‑rendered site with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://reputemap.com/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: ReputeMap provides a multi-location Google review management platform that helps businesses and agencies collect, monitor, and respond to Google reviews across many locations. It offers tools such as review request generators, AI‑drafted reply assistants, alert notifications via SMS/WhatsApp, white‑label reporting, and a review inbox dashboard. Plans start at $19/mo with a 14‑day free trial, and the service includes a free Review Growth Kit with templates and scripts.
image: https://reputemap.com/og.png
json_schemas:
- name: GetApiV1LocationsResponse
  property_count: 2
  slug: reputemap-com-get-api-v1-locations-response
- name: GetApiV1StatsResponse
  property_count: 3
  slug: reputemap-com-get-api-v1-stats-response
- name: GetApiV1UsageResponse
  property_count: 5
  slug: reputemap-com-get-api-v1-usage-response
- name: GetV4AccountsAccountidLocationsLocationidReviewsResponse
  property_count: 2
  slug: reputemap-com-get-v4-accounts-accountid-locations-locationid-reviews-response
- name: PostApiV1ReviewRequestsRequest
  property_count: 3
  slug: reputemap-com-post-api-v1-review-requests-request
jsonld:
- class_count: 5
  name: Reputemap Com Context
  property_count: 15
  slug: reputemap-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at reputemap.com.
  name: ReputeMap MCP Server
  slug: reputemap-com-mcp-yml
modified: '2026-11-23'
name: ReputeMap
nav: Providers
network: true
overview: 'ReputeMap is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Review Management, Google Reviews, Software-as-a-Service, Multi-Location, and Agency.


  The ReputeMap catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ReputeMap''s developer surface includes authentication, changelog, getting-started guide, documentation, API reference, pricing, and 17 more developer resources.'
plans:
- name: ReputeMap Plans Pricing
  plan_count: 6
  slug: reputemap-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: ReputeMap API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 1
  slug: reputemap-com-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 39.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.79
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 39.5
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.8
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ReputeMap Authentication
  slug: reputemap-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ReputeMap Domain Security
  slug: reputemap-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reputemap-com
tags:
- Review Management
- Google Reviews
- Software-as-a-Service
- Multi-Location
- Agency
website: https://reputemap.com/
---
