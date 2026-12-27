---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 34.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: FetchPan provides a file download API documented at the developer portal. No public OpenAPI spec is available; access requires authentication.
  name: FetchPan API
  slug: fetchpan-api
- description: 'FetchPan API as documented publicly: 15 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: FetchPan API
  slug: fetchpan-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/fetchpan-com/plans/fetchpan-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fetchpan-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fetchpan-com/rules/fetchpan-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fetchpan-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fetchpan-com/json-ld/fetchpan-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fetchpan-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fetchpan-com/vocabulary/fetchpan-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fetchpan-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fetchpan-com/data-model/fetchpan-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fetchpan-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/fetchpan-com/conformance/fetchpan-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fetchpan-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fetchpan-com/llms/fetchpan-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fetchpan-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fetchpan-com/mcp/fetchpan-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fetchpan-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fetchpan-com/well-known/fetchpan-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fetchpan-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fetchpan-com/hosts/fetchpan-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fetchpan-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fetchpan-com/vendors/fetchpan-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fetchpan-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fetchpan.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fetchpan.com/privacy
- group: start
  title: ''
  type: Login
  url: https://fetchpan.com/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fetchpan.com/developers
- group: auth
  href: https://artifacts.apis.io/fetchpan-com/security/fetchpan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fetchpan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fetchpan.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fetchpan.com/downloaders
- group: start
  title: ''
  type: GettingStarted
  url: https://fetchpan.com/why
- group: commercial
  title: ''
  type: Pricing
  url: https://fetchpan.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://fetchpan.com/faq
- group: agent
  title: ''
  type: MCP
  url: https://fetchpan.com/mcp-server
coverage:
  detail: Developer portal requires sign‑in to access API documentation and no public OpenAPI spec is available.
  evidence:
  - status: 401
    url: https://fetchpan.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-07'
description: FetchPan offers a free service to download links from Rapidgator, Katfile, Baidu, Quark and PikPak. Users get one file daily without sign‑up, with optional paid plans for faster downloads. The platform supports multiple languages and provides a simple web interface for quick file retrieval.
image: https://fetchpan.com/og.png
json_schemas:
- name: GetV1WebJobsIdResponse
  property_count: 2
  slug: fetchpan-com-get-v1-web-jobs-id-response
- name: PostJobsIdDownloadRequest
  property_count: 1
  slug: fetchpan-com-post-jobs-id-download-request
- name: PostJobsRequest
  property_count: 2
  slug: fetchpan-com-post-jobs-request
- name: PostV1WebJobsIdDownloadRequest
  property_count: 1
  slug: fetchpan-com-post-v1-web-jobs-id-download-request
- name: PostV1WebJobsIdDownloadResponse
  property_count: 1
  slug: fetchpan-com-post-v1-web-jobs-id-download-response
- name: PostV1WebJobsRequest
  property_count: 1
  slug: fetchpan-com-post-v1-web-jobs-request
jsonld:
- class_count: 7
  name: Fetchpan Com Context
  property_count: 6
  slug: fetchpan-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at fetchpan.com requiring OAuth.
  name: FetchPan MCP Server
  slug: fetchpan-com-mcp-yml
modified: '2026-11-07'
name: FetchPan
nav: Providers
network: true
overview: 'FetchPan is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Downloads, File Sharing, Multi-language, and Cloud.


  The FetchPan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FetchPan''s developer surface includes documentation, getting-started guide, pricing, support, and 18 more developer resources.'
plans:
- name: FetchPan Plans Pricing
  plan_count: 4
  slug: fetchpan-com-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: FetchPan API Rules
  rule_count: 35
  severity_counts:
    error: 30
    hint: 0
    info: 2
    warn: 3
  slug: fetchpan-com-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 33.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.11
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.1
    developer_ergonomics: 34.9
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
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
- kind: domain-security
  name: FetchPan Domain Security
  slug: fetchpan-com-domain-security
  summary_line: TLSv1.3
slug: fetchpan-com
tags:
- Downloads
- File Sharing
- Multi-language
- Cloud
website: https://fetchpan.com/
---
