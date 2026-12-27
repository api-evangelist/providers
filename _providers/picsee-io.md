---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 43.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: PicSee Inc. Agentic Access
  operation_count: 17
  slug: picsee-io-agentic-access
  summary_line: 17 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.pics.ee
  baseurl_source: declared
  description: Click analytics — overview, daily clicks, platform, referrer, country, and audience labels.
  name: PicSee Inc. Analytics API
  slug: picsee-io-analytics-api
- baseURL: https://api.pics.ee
  baseurl_source: declared
  description: Endpoints exclusively available to authorized security partners.
  name: PicSee Inc. Authorized Security Partners Only API
  slug: picsee-io-authorized-security-partners-only-api
- baseURL: https://api.pics.ee
  baseurl_source: declared
  description: Account-level endpoints — API plan & usage, domains, tags, tracking tools.
  name: PicSee Inc. My Account API
  slug: picsee-io-my-account-api
- baseURL: https://api.pics.ee
  baseurl_source: declared
  description: Create, list, edit, batch create, and delete short links.
  name: PicSee Inc. Short Links API
  slug: picsee-io-short-links-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/picsee-io/capabilities/picsee-io-capability-edges.yml
  title: PicSee Inc. Business Capability Map
  type: CapabilityMap
  url: capabilities/picsee-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/picsee-io/agentic-access/picsee-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/picsee-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/picsee-io/plans/picsee-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/picsee-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/picsee-io/rules/picsee-io-rules.yml
  title: ''
  type: Spectral
  url: rules/picsee-io-rules.yml
- group: design
  href: https://artifacts.apis.io/picsee-io/json-ld/picsee-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/picsee-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/picsee-io/vocabulary/picsee-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/picsee-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/picsee-io/data-model/picsee-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/picsee-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/picsee-io/errors/picsee-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/picsee-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/picsee-io/conformance/picsee-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/picsee-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/picsee-io/llms/picsee-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/picsee-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/picsee-io/mcp/picsee-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/picsee-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/picsee-io/well-known/picsee-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/picsee-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/picsee-io/hosts/picsee-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/picsee-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/picsee-io/vendors/picsee-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/picsee-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://picsee.io/security
- group: start
  title: ''
  type: Login
  url: https://picsee.io/login
- group: auth
  href: https://artifacts.apis.io/picsee-io/authentication/picsee-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/picsee-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/picsee-io/security/picsee-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picsee-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://picsee.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://picsee.io/en/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://picsee.io/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://picsee.io/en/policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://picsee.io/en/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://picsee.io/en/developers
- group: operate
  title: ''
  type: Support
  url: https://picsee.io/en/help
created: '2026-11-20'
description: PicSee Inc. provides a URL shortening service with a free API, analytics, QR codes, and bulk shortening. Founded in 2016, it serves millions of links monthly across Asia and globally, offering customizable domains, UTM builder, and enterprise features. The company emphasizes data transparency for marketers and operates a remote MCP server for API access.
image: https://wcdn.pse.im/website/picsee_v3_og.png
json_schemas:
- name: ApiStatus
  property_count: 7
  slug: picsee-io-api-status
- name: LinkAnalytics
  property_count: 11
  slug: picsee-io-link-analytics
- name: LinkEditRequest
  property_count: 12
  slug: picsee-io-link-edit-request
- name: Link
  property_count: 13
  slug: picsee-io-link
- name: Links
  property_count: 0
  slug: picsee-io-links
- name: LinksSearchParams
  property_count: 4
  slug: picsee-io-links-search-params
jsonld:
- class_count: 8
  name: Picsee Io Context
  property_count: 39
  slug: picsee-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.picsee.io.
  name: PicSee Inc. MCP Server
  slug: picsee-io-mcp-yml
modified: '2026-11-20'
name: PicSee Inc.
nav: Providers
network: true
overview: 'PicSee Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Analytics API, Authorized Security Partners Only API, My Account API, and 1 more. Tagged areas include URL Shorteners, Analytics, QR Codes, and Bulk.


  The PicSee Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PicSee Inc.''s developer surface includes authentication, pricing, documentation, support, and 21 more developer resources.'
plans:
- name: PicSee Inc. Plans Pricing
  plan_count: 4
  slug: picsee-io-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: PicSee Inc. API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: picsee-io-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 48.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.1
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 68.6
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: PicSee Inc. Authentication
  slug: picsee-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: PicSee Inc. Domain Security
  slug: picsee-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: picsee-io
tags:
- URL Shorteners
- Analytics
- QR Codes
- Bulk
website: https://picsee.io/
---
