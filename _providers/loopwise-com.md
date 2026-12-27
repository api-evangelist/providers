---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GraphQL API for third‑party applications to access school data (currently preview, not publicly available)
  name: Loopwise Admin API
  slug: loopwise-admin-api
- description: 'Loopwise API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Loopwise API
  slug: loopwise-com-api
artifact_total: 16
asyncapis:
- description: ''
  name: Loopwise Com Webhooks
  slug: loopwise-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/loopwise-com/capabilities/loopwise-com-capability-edges.yml
  title: Loopwise Business Capability Map
  type: CapabilityMap
  url: capabilities/loopwise-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/loopwise-com/rate-limits/loopwise-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/loopwise-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/loopwise-com/plans/loopwise-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loopwise-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/loopwise-com/rules/loopwise-com-rules.yml
  title: ''
  type: Spectral
  url: rules/loopwise-com-rules.yml
- group: design
  href: https://artifacts.apis.io/loopwise-com/json-ld/loopwise-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loopwise-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/loopwise-com/vocabulary/loopwise-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loopwise-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/loopwise-com/asyncapi/loopwise-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/loopwise-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/loopwise-com/data-model/loopwise-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loopwise-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/loopwise-com/changelog/loopwise-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/loopwise-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/loopwise-com/conventions/loopwise-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loopwise-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/loopwise-com/authentication/loopwise-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loopwise-com-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.loopwise.com/api/versioning
- group: design
  href: https://artifacts.apis.io/loopwise-com/lifecycle/loopwise-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/loopwise-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/loopwise-com/conformance/loopwise-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loopwise-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loopwise-com/llms/loopwise-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loopwise-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/loopwise-com/mcp/loopwise-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/loopwise-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/loopwise-com/well-known/loopwise-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loopwise-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/loopwise-com/hosts/loopwise-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loopwise-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/loopwise-com/vendors/loopwise-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loopwise-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/loopwise-com/packages/loopwise-com-packages.yml
  title: ''
  type: SDKs
  url: packages/loopwise-com-packages.yml
- group: build
  href: https://artifacts.apis.io/loopwise-com/packages/loopwise-com-packages.yml
  title: ''
  type: Packages
  url: packages/loopwise-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.loopwise.com/
- group: start
  title: ''
  type: Login
  url: https://app.loopwise.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/loopwise
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.loopwise.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.loopwise.com/reference/scopes
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.loopwise.com/guides/oauth-quickstart
- group: auth
  href: https://artifacts.apis.io/loopwise-com/security/loopwise-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loopwise-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loopwise.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.loopwise.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://loopwise.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loopwise.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loopwise.com/terms
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loopwise/skills
created: '2026-11-17'
description: Loopwise provides an online course platform that enables creators to launch courses, run memberships, and integrate AI agents via MCP and OAuth. The platform offers a free starter plan with no credit card required, and paid tiers with advanced features such as custom domains, analytics, and white‑label branding. Loopwise emphasizes agent‑native learning experiences, allowing AI to act on behalf of learners, and includes built‑in payment processing and certification tools.
json_schemas:
- name: GetApiOauthUserinfoResponse
  property_count: 6
  slug: loopwise-com-get-api-oauth-userinfo-response
- name: GetApiV1ZapiersMeResponse
  property_count: 3
  slug: loopwise-com-get-api-v1-zapiers-me-response
- name: GetV1ApiV1ZapiersEnrollCourseResponse
  property_count: 3
  slug: loopwise-com-get-v1-api-v1-zapiers-enroll-course-response
- name: GetWellKnownOauthAuthorizationServerResponse
  property_count: 15
  slug: loopwise-com-get-well-known-oauth-authorization-server-response
- name: PostApiOauthIntrospectResponse
  property_count: 5
  slug: loopwise-com-post-api-oauth-introspect-response
- name: PostApiOauthUserinfoResponse
  property_count: 6
  slug: loopwise-com-post-api-oauth-userinfo-response
jsonld:
- class_count: 15
  name: Loopwise Com Context
  property_count: 44
  slug: loopwise-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at changelog.loopwise.com.
  name: Loopwise MCP Server
  slug: loopwise-com-mcp-yml
modified: '2026-11-17'
name: Loopwise
nav: Providers
network: true
overview: 'Loopwise is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Online Courses, AI Integration, Membership, and Software-as-a-Service.


  The Loopwise catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Loopwise''s developer surface includes changelog, authentication, support, API reference, getting-started guide, documentation, pricing, and 27 more developer resources.'
plans:
- name: Loopwise Plans Pricing
  plan_count: 3
  slug: loopwise-com-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Loopwise Rate Limits
  slug: loopwise-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Loopwise API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 1
  slug: loopwise-com-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 18.4
      score: 18.7
      weight: 0.15
    base: 48.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.87
  coverage:
    artifact_dirs: 27
    catalog_earned: 75.8
    catalog_earned_first_party: 20.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 57.4
    discoverability: 73.3
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.9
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loopwise-com/loopwise-com-2026-12-08T225316.png
security:
- kind: authentication
  name: Loopwise Authentication
  slug: loopwise-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Loopwise Domain Security
  slug: loopwise-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: loopwise-com
tags:
- Education
- Online Courses
- AI Integration
- Membership
- Software-as-a-Service
website: https://loopwise.com/
---
