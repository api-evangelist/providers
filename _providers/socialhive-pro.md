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
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for SocialHive platform providing social media management and automation.
  name: SocialHive API
  slug: socialhive-api
- baseURL: https://platform.socialhive.pro
  baseurl_source: declared
  description: 'SocialHive Pro API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SocialHive Pro API
  slug: socialhive-pro-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/socialhive-pro/rules/socialhive-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/socialhive-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/socialhive-pro/json-ld/socialhive-pro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/socialhive-pro-context.jsonld
- group: design
  href: https://artifacts.apis.io/socialhive-pro/vocabulary/socialhive-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/socialhive-pro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/socialhive-pro/data-model/socialhive-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/socialhive-pro-data-model.yml
- group: design
  href: https://artifacts.apis.io/socialhive-pro/conformance/socialhive-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/socialhive-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/socialhive-pro/llms/socialhive-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialhive-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/socialhive-pro/mcp/socialhive-pro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/socialhive-pro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/socialhive-pro/well-known/socialhive-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socialhive-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/socialhive-pro/hosts/socialhive-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socialhive-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/socialhive-pro/vendors/socialhive-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socialhive-pro-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.socialhive.pro/security
- group: start
  title: ''
  type: Login
  url: https://platform.socialhive.pro/login
- group: auth
  href: https://artifacts.apis.io/socialhive-pro/security/socialhive-pro-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/socialhive-pro-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/socialhive-pro/security/socialhive-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialhive-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socialhive.pro/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.socialhive.pro/developers
- group: company
  title: ''
  type: Blog
  url: https://www.socialhive.pro/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.socialhive.pro/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.socialhive.pro/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.socialhive.pro/privacy
coverage:
  checked: '2026-11-25'
  detail: Developer portal pages render API documentation via JavaScript without providing a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.socialhive.pro/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: 'socialhive-pro is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.socialhive.pro/opengraph-image?09c2562ea6ca9f8e
json_schemas:
- name: PostApiV1PublishRequest
  property_count: 4
  slug: socialhive-pro-post-api-v1-publish-request
jsonld:
- class_count: 1
  name: Socialhive Pro Context
  property_count: 4
  slug: socialhive-pro-context
layout: provider
mcp_servers:
- description: Remote MCP server at platform.socialhive.pro.
  name: SocialHive Pro MCP Server
  slug: socialhive-pro-mcp-yml
modified: '2026-11-24'
name: SocialHive Pro
nav: Providers
network: true
overview: 'SocialHive Pro is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The SocialHive Pro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SocialHive Pro''s developer surface includes engineering blog, pricing, and 18 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: SocialHive Pro API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: socialhive-pro-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 25.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.08
  coverage:
    artifact_dirs: 17
    catalog_earned: 43.2
    catalog_earned_first_party: 0.0
    catalog_gap: 71.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.1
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
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SocialHive Pro Domain Security
  slug: socialhive-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SocialHive Pro Trust Center
  slug: socialhive-pro-trust-center
  summary_line: trust center published
slug: socialhive-pro
tags:
- Company
website: https://socialhive.pro/
---
