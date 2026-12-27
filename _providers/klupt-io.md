---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Klupt Instagram API Agentic Access
  operation_count: 44
  slug: klupt-io-agentic-access
  summary_line: 44 operations
api_count: 1
apis:
- baseURL: https://api.klupt.io/v1
  baseurl_source: declared
  description: The Account API from Klupt Instagram API, for account.
  name: Klupt Instagram API Account API
  slug: klupt-io-account-api
- baseURL: https://api.klupt.io/v1
  baseurl_source: declared
  description: The Audio API from Klupt Instagram API, for audio.
  name: Klupt Instagram API Audio API
  slug: klupt-io-audio-api
- baseURL: https://api.klupt.io/v1
  baseurl_source: declared
  description: The Comments API from Klupt Instagram API, for comments.
  name: Klupt Instagram API Comments API
  slug: klupt-io-comments-api
- baseURL: https://api.klupt.io/v1
  baseurl_source: declared
  description: The Hashtags API from Klupt Instagram API, for hashtags.
  name: Klupt Instagram API Hashtags API
  slug: klupt-io-hashtags-api
- baseURL: https://api.klupt.io/v1
  baseurl_source: declared
  description: The Highlights API from Klupt Instagram API, for highlights.
  name: Klupt Instagram API Highlights API
  slug: klupt-io-highlights-api
- baseURL: https://api.klupt.io/v1
  baseurl_source: declared
  description: The Places API from Klupt Instagram API, for places.
  name: Klupt Instagram API Places API
  slug: klupt-io-places-api
- baseURL: https://api.klupt.io/v1
  baseurl_source: declared
  description: The Posts API from Klupt Instagram API, for posts.
  name: Klupt Instagram API Posts API
  slug: klupt-io-posts-api
- baseURL: https://api.klupt.io/v1
  baseurl_source: declared
  description: The Search API from Klupt Instagram API, for search.
  name: Klupt Instagram API Search API
  slug: klupt-io-search-api
- baseURL: https://api.klupt.io/v1
  baseurl_source: declared
  description: The Stories API from Klupt Instagram API, for stories.
  name: Klupt Instagram API Stories API
  slug: klupt-io-stories-api
- baseURL: https://api.klupt.io/v1
  baseurl_source: declared
  description: The Users API from Klupt Instagram API, for users.
  name: Klupt Instagram API Users API
  slug: klupt-io-users-api
- baseURL: https://api.klupt.io/v1
  baseurl_source: declared
  description: The Utilities API from Klupt Instagram API, for utilities.
  name: Klupt Instagram API Utilities API
  slug: klupt-io-utilities-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/klupt-io/agentic-access/klupt-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/klupt-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/klupt-io/rate-limits/klupt-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/klupt-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/klupt-io/plans/klupt-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klupt-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/klupt-io/rules/klupt-io-rules.yml
  title: ''
  type: Spectral
  url: rules/klupt-io-rules.yml
- group: design
  href: https://artifacts.apis.io/klupt-io/json-ld/klupt-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/klupt-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/klupt-io/vocabulary/klupt-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/klupt-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/klupt-io/data-model/klupt-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/klupt-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/klupt-io/changelog/klupt-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/klupt-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/klupt-io/conventions/klupt-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/klupt-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/klupt-io/authentication/klupt-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/klupt-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/klupt-io/lifecycle/klupt-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/klupt-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/klupt-io/lifecycle/klupt-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/klupt-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/klupt-io/errors/klupt-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/klupt-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/klupt-io/conformance/klupt-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klupt-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/klupt-io/llms/klupt-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klupt-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/klupt-io/mcp/klupt-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/klupt-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/klupt-io/well-known/klupt-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klupt-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/klupt-io/hosts/klupt-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/klupt-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/klupt-io/vendors/klupt-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/klupt-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.klupt.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://api.klupt.io/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://klupt.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://klupt.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oxynlabs
- group: docs
  title: ''
  type: Documentation
  url: https://api.klupt.io/docs
- group: company
  title: ''
  type: Blog
  url: https://klupt.io/blog
- group: start
  title: ''
  type: Login
  url: https://api.klupt.io/login
- group: start
  title: ''
  type: GettingStarted
  url: https://api.klupt.io/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://api.klupt.io/changelog
- group: auth
  href: https://artifacts.apis.io/klupt-io/security/klupt-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klupt-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://klupt.io/
created: '2026-12-25'
description: Klupt Instagram API provides a service that tracks public Instagram accounts to show who they have recently followed and who follows them, without requiring login or authentication. The platform offers real‑time notifications via Telegram, email, or its Android app, and includes editorial guides and blog posts on Instagram tracking techniques. It emphasizes privacy by never storing user credentials and operates entirely through publicly available Instagram data.
image: https://klupt.io/og/home.jpg
jsonld:
- class_count: 18
  name: Klupt Io Context
  property_count: 68
  slug: klupt-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.klupt.io.
  name: Klupt Instagram API MCP Server
  slug: klupt-io-mcp-yml
modified: '2026-12-25'
name: Klupt Instagram API
nav: Providers
network: true
overview: 'Klupt Instagram API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Audio API, Comments API, and 8 more. Tagged areas include Instagram, Follow Tracker, Alerts, and No-Login.


  The Klupt Instagram API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Klupt Instagram API''s developer surface includes changelog, authentication, pricing, documentation, engineering blog, getting-started guide, API reference, and 24 more developer resources.'
plans:
- name: Klupt Instagram API Plans Pricing
  plan_count: 4
  slug: klupt-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Klupt Instagram API Rate Limits
  slug: klupt-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Klupt Instagram API API Rules
  rule_count: 63
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 11
  slug: klupt-io-rules
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 55.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.22
  coverage:
    artifact_dirs: 24
    catalog_earned: 63.8
    catalog_earned_first_party: 20.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.7
    developer_ergonomics: 41.9
    discoverability: 58.3
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Klupt Instagram API Authentication
  slug: klupt-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Klupt Instagram API Domain Security
  slug: klupt-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: klupt-io
tags:
- Instagram
- Follow Tracker
- Alerts
- No-Login
website: https://klupt.io/
---
