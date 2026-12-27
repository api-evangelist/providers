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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Inside API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Inside API
  slug: inside-ad-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/inside-ad/rules/inside-ad-rules.yml
  title: ''
  type: Spectral
  url: rules/inside-ad-rules.yml
- group: design
  href: https://artifacts.apis.io/inside-ad/json-ld/inside-ad-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inside-ad-context.jsonld
- group: design
  href: https://artifacts.apis.io/inside-ad/vocabulary/inside-ad-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inside-ad-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inside-ad/data-model/inside-ad-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inside-ad-data-model.yml
- group: design
  href: https://artifacts.apis.io/inside-ad/conformance/inside-ad-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inside-ad-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inside-ad/llms/inside-ad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inside-ad-llms.txt
- group: agent
  href: https://artifacts.apis.io/inside-ad/mcp/inside-ad-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/inside-ad-mcp.yml
- group: agent
  href: https://artifacts.apis.io/inside-ad/well-known/inside-ad-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inside-ad-well-known.yml
- group: other
  href: https://artifacts.apis.io/inside-ad/hosts/inside-ad-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inside-ad-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://inside.ad/en/telegram-ads/news
- group: start
  title: ''
  type: Login
  url: https://inside.ad/en/login
- group: company
  title: ''
  type: Blog
  url: https://blog.inside.ad/en
- group: docs
  title: ''
  type: APIReference
  url: https://inside.ad/llms.txt
- group: auth
  href: https://artifacts.apis.io/inside-ad/security/inside-ad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inside-ad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inside.ad/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inside.ad/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inside.ad/privacy-policy.html
- group: docs
  title: ''
  type: Documentation
  url: https://wiki.insideads.net/
- group: operate
  title: ''
  type: Support
  url: https://t.me/InsideAds_Support_bot
coverage:
  checked: '2026-11-12'
  detail: GraphQL endpoint requires POST introspection which is blocked, and OpenAPI spec is absent (404).
  evidence:
  - status: 200
    url: https://wiki.insideads.net/graphql
  - status: 404
    url: https://api.inside.ad/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-12'
description: Inside is an AI‑powered platform that helps creators and advertisers grow audiences, monetize content, and collaborate. It offers tools for content planning, automatic publishing across channels, audience analytics, and revenue generation through ads and sponsorships. The service supports creators of all sizes, providing a dashboard, AI copilot, and community resources to streamline the creator journey from idea to income.
json_schemas:
- name: PostAdsUploadimageRequest
  property_count: 1
  slug: inside-ad-post-ads-uploadimage-request
- name: PostAdsUploadimageResponse
  property_count: 1
  slug: inside-ad-post-ads-uploadimage-response
jsonld:
- class_count: 2
  name: Inside Ad Context
  property_count: 2
  slug: inside-ad-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.insideads.net.
  name: Inside MCP Server
  slug: inside-ad-mcp-yml
modified: '2026-11-12'
name: Inside
nav: Providers
network: true
overview: 'Inside is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Creator Platform, Advertising, Monetization, and Collaboration.


  The Inside catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inside''s developer surface includes engineering blog, API reference, documentation, support, and 15 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Inside API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: inside-ad-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 27.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.54
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 22.2
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inside-ad/inside-ad-2026-12-08T220713.png
security:
- kind: domain-security
  name: Inside Domain Security
  slug: inside-ad-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: inside-ad
tags:
- Artificial Intelligence
- Creator Platform
- Advertising
- Monetization
- Collaboration
- Platform
website: https://inside.ad/
---
