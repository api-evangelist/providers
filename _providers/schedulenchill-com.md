---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Schedule & Chill API as documented publicly: 33 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Schedule & Chill API
  slug: schedulenchill-com-api
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/schedulenchill-com/rate-limits/schedulenchill-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/schedulenchill-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/schedulenchill-com/plans/schedulenchill-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/schedulenchill-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/schedulenchill-com/rules/schedulenchill-com-rules.yml
  title: ''
  type: Spectral
  url: rules/schedulenchill-com-rules.yml
- group: design
  href: https://artifacts.apis.io/schedulenchill-com/json-ld/schedulenchill-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/schedulenchill-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/schedulenchill-com/vocabulary/schedulenchill-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/schedulenchill-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/schedulenchill-com/data-model/schedulenchill-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/schedulenchill-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/schedulenchill-com/changelog/schedulenchill-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/schedulenchill-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/schedulenchill-com/security/schedulenchill-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/schedulenchill-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/schedulenchill-com/authentication/schedulenchill-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/schedulenchill-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/schedulenchill-com/conformance/schedulenchill-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/schedulenchill-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/schedulenchill-com/llms/schedulenchill-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/schedulenchill-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/schedulenchill-com/mcp/schedulenchill-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/schedulenchill-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/schedulenchill-com/well-known/schedulenchill-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/schedulenchill-com-security.txt
- group: agent
  href: https://artifacts.apis.io/schedulenchill-com/well-known/schedulenchill-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/schedulenchill-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/schedulenchill-com/hosts/schedulenchill-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/schedulenchill-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/schedulenchill-com/vendors/schedulenchill-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/schedulenchill-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://schedulenchill.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://schedulenchill.com/help/developers/reference/errors
- group: start
  title: ''
  type: GettingStarted
  url: https://schedulenchill.com/help/developers/quickstart
- group: auth
  href: https://artifacts.apis.io/schedulenchill-com/security/schedulenchill-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/schedulenchill-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/schedulenchill-com/security/schedulenchill-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schedulenchill-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://schedulenchill.com/
- group: docs
  title: ''
  type: Documentation
  url: https://schedulenchill.com/help/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://schedulenchill.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://schedulenchill.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://schedulenchill.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://schedulenchill.com/help
- group: company
  title: ''
  type: Blog
  url: https://schedulenchill.com/blog
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://schedulenchill.com/mcp
  - status: 200
    url: https://schedulenchill.com/
  reason: partner-login
  state: gated
created: '2026-11-23'
description: Schedule & Chill provides a free social media scheduling platform that lets users post videos across multiple channels such as YouTube, TikTok, LinkedIn, Bluesky, and Mastodon. It also offers an MCP server with a REST API and AI tool integrations, enabling developers to embed multi‑platform posting into their applications. The service includes a media library, bulk CSV import, and supports popular AI assistants like Claude, ChatGPT, and Cursor. All features are available at no cost during the beta phase.
image: https://schedulenchill.com/og/default.png
json_schemas:
- name: GetApiApiKeysResponse
  property_count: 6
  slug: schedulenchill-com-get-api-api-keys-response
- name: GetApiMediaIdResponse
  property_count: 12
  slug: schedulenchill-com-get-api-media-id-response
- name: PostApiAccountsResponse
  property_count: 5
  slug: schedulenchill-com-post-api-accounts-response
- name: PostApiMediaUploadsRequest
  property_count: 7
  slug: schedulenchill-com-post-api-media-uploads-request
- name: PostApiMediaUploadsResponse
  property_count: 5
  slug: schedulenchill-com-post-api-media-uploads-response
- name: PutApiMediaIdResponse
  property_count: 8
  slug: schedulenchill-com-put-api-media-id-response
jsonld:
- class_count: 22
  name: Schedulenchill Com Context
  property_count: 53
  slug: schedulenchill-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at schedulenchill.com.
  name: Schedule & Chill MCP Server
  slug: schedulenchill-com-mcp-yml
modified: '2026-11-23'
name: Schedule & Chill
nav: Providers
network: true
overview: 'Schedule & Chill is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Scheduling, Free, and MCP.


  The Schedule & Chill catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Schedule & Chill''s developer surface includes changelog, authentication, API reference, getting-started guide, documentation, pricing, support, and 21 more developer resources.'
plans:
- name: Schedule & Chill Plans Pricing
  plan_count: 2
  slug: schedulenchill-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Schedule & Chill Rate Limits
  slug: schedulenchill-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Schedule & Chill API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 4
  slug: schedulenchill-com-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 43.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 72.8
    catalog_earned_first_party: 20.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 46.5
    discoverability: 68.3
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.6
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Schedule & Chill Authentication
  slug: schedulenchill-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Schedule & Chill Domain Security
  slug: schedulenchill-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Schedule & Chill Vulnerability Disclosure
  slug: schedulenchill-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: schedulenchill-com
tags:
- Social Media
- Scheduling
- Free
- MCP
website: https://schedulenchill.com/
---
