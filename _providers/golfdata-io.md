---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: golfdata.io Agentic Access
  operation_count: 14
  slug: golfdata-io-agentic-access
  summary_line: 14 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.golfdata.io
  baseurl_source: declared
  description: The customer's own usage.
  name: golfdata.io Account API
  slug: golfdata-io-account-api
- baseURL: https://api.golfdata.io
  baseurl_source: declared
  description: Clubs with their courses and metadata.
  name: golfdata.io Clubs API
  slug: golfdata-io-clubs-api
- baseURL: https://api.golfdata.io
  baseurl_source: declared
  description: Course layouts with par, stroke index, tees and ratings.
  name: golfdata.io Courses API
  slug: golfdata-io-courses-api
- baseURL: https://api.golfdata.io
  baseurl_source: declared
  description: A whole country as one file.
  name: golfdata.io Download API
  slug: golfdata-io-download-api
- baseURL: https://api.golfdata.io
  baseurl_source: declared
  description: Error reports from customers.
  name: golfdata.io Feedback API
  slug: golfdata-io-feedback-api
- baseURL: https://api.golfdata.io
  baseurl_source: declared
  description: Release, coverage and change information.
  name: golfdata.io Meta API
  slug: golfdata-io-meta-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/golfdata-io/agentic-access/golfdata-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/golfdata-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/golfdata-io/rate-limits/golfdata-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/golfdata-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/golfdata-io/plans/golfdata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/golfdata-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/golfdata-io/rules/golfdata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/golfdata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/golfdata-io/json-ld/golfdata-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/golfdata-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/golfdata-io/vocabulary/golfdata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/golfdata-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/golfdata-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/golfdata-io/data-model/golfdata-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/golfdata-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/golfdata-io/changelog/golfdata-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/golfdata-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/golfdata-io/conventions/golfdata-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/golfdata-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/golfdata-io/lifecycle/golfdata-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/golfdata-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/golfdata-io/lifecycle/golfdata-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/golfdata-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/golfdata-io/errors/golfdata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/golfdata-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/golfdata-io/conformance/golfdata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/golfdata-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/golfdata-io/overlays/golfdata-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/golfdata-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/golfdata-io/llms/golfdata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/golfdata-io-llms.txt
- group: build
  href: https://artifacts.apis.io/golfdata-io/mcp/golfdata-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/golfdata-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/golfdata-io/mcp/golfdata-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/golfdata-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/golfdata-io/well-known/golfdata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/golfdata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/golfdata-io/hosts/golfdata-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/golfdata-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/golfdata-io/vendors/golfdata-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/golfdata-io-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.golfdata.io</span
- group: auth
  href: https://artifacts.apis.io/golfdata-io/authentication/golfdata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/golfdata-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/golfdata-io/security/golfdata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/golfdata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://golfdata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://golfdata.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://golfdata.io/docs/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://golfdata.io/docs/
- group: other
  title: ''
  type: Playground
  url: https://golfdata.io/docs/playground/
- group: docs
  title: ''
  type: MCPDocumentation
  url: https://golfdata.io/docs/mcp/
- group: operate
  title: ''
  type: ChangeLog
  url: https://golfdata.io/releases/
- group: commercial
  title: ''
  type: Pricing
  url: https://golfdata.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://golfdata.io/login/?path=code
- group: start
  title: ''
  type: Login
  url: https://golfdata.io/login/?returning=1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://golfdata.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://golfdata.io/privacy/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@golfdata.io
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/golfdata-7386009/golfdata-io-golf-api
- group: docs
  title: ''
  type: PostmanDocumentation
  url: https://documenter.getpostman.com/view/60292708/2sBYHbsbpS
created: '2026-12-25'
description: golfdata.io is a golf course data provider offering a REST API, an MCP server for AI assistants and per-country CSV downloads. A single request returns a whole course as JSON, including par and stroke index for every hole, the length from each tee, course rating and slope for men and women, club details and green GPS coordinates, with data refreshed through regular release updates and a free trial tier.
image: https://golfdata.io/assets/og.png
json_schemas:
- name: ClubList
  property_count: 6
  slug: golfdata-io-club-list
- name: Club
  property_count: 9
  slug: golfdata-io-club
- name: CourseDetail
  property_count: 21
  slug: golfdata-io-course-detail
- name: CourseList
  property_count: 4
  slug: golfdata-io-course-list
- name: Meta
  property_count: 7
  slug: golfdata-io-meta
- name: Usage
  property_count: 15
  slug: golfdata-io-usage
jsonld:
- class_count: 37
  name: Golfdata Io Context
  property_count: 110
  slug: golfdata-io-context
layout: provider
mcp_servers:
- description: 'Official hosted MCP server from golfdata.io (Streamable HTTP). It exposes golf club, course, scorecard, rating/slope, green-position, release and usage data as ten read-only tools. These tools return '
  name: golfdata.io MCP server
  slug: golfdata-io-mcp-server
modified: '2026-12-25'
name: golfdata.io
nav: Providers
network: true
overview: 'golfdata.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Clubs API, Courses API, and 3 more. Tagged areas include Company, Golf, Golf Courses, Sports, and Scorecards.


  The golfdata.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  golfdata.io''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 32 more developer resources.'
plans:
- name: golfdata.io Plans Pricing
  plan_count: 7
  slug: golfdata-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 4
  name: golfdata.io Rate Limits
  slug: golfdata-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: golfdata.io API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: golfdata-io-rules
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.51
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.3
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: golfdata.io Authentication
  slug: golfdata-io-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: golfdata.io Domain Security
  slug: golfdata-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: download-a-country
  slug: golfdata-io-download-a-country
  url: https://artifacts.apis.io/golfdata-io/skills/golfdata-io-download-a-country.md
- name: get-a-course-scorecard
  slug: golfdata-io-get-a-course-scorecard
  url: https://artifacts.apis.io/golfdata-io/skills/golfdata-io-get-a-course-scorecard.md
- name: sync-course-changes
  slug: golfdata-io-sync-course-changes
  url: https://artifacts.apis.io/golfdata-io/skills/golfdata-io-sync-course-changes.md
slug: golfdata-io
tags:
- Company
- Golf
- Golf Courses
- Sports
- Scorecards
- Course Rating
- GPS
- Geolocation
- CSV
- MCP
website: https://golfdata.io/
---
