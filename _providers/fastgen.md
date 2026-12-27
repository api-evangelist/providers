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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://{project}.fastgenapp.com
  baseurl_source: declared
  description: The User Management Hub endpoints every Fastgen project exposes on its own fastgenapp.com host -- email/password sign-up and sign-in, session refresh, email verification, password reset and user ident
  name: Fastgen User Management API
  slug: fastgen-api
artifact_total: 16
common:
- group: build
  href: https://artifacts.apis.io/fastgen/integrations/fastgen-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fastgen-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/fastgen/rate-limits/fastgen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fastgen-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fastgen/plans/fastgen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fastgen-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fastgen/rules/fastgen-rules.yml
  title: ''
  type: Spectral
  url: rules/fastgen-rules.yml
- group: design
  href: https://artifacts.apis.io/fastgen/json-ld/fastgen-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fastgen-context.jsonld
- group: design
  href: https://artifacts.apis.io/fastgen/vocabulary/fastgen-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fastgen-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fastgen/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fastgen/data-model/fastgen-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fastgen-data-model.yml
- group: design
  href: https://artifacts.apis.io/fastgen/conventions/fastgen-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fastgen-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fastgen/authentication/fastgen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fastgen-authentication.yml
- group: design
  href: https://artifacts.apis.io/fastgen/lifecycle/fastgen-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fastgen-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fastgen/conformance/fastgen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fastgen-conformance.yml
- group: other
  href: https://artifacts.apis.io/fastgen/overlays/fastgen-fastgen-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fastgen-fastgen-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fastgen/llms/fastgen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fastgen-llms.txt
- group: other
  href: https://artifacts.apis.io/fastgen/a2a/fastgen-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fastgen-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fastgen/well-known/fastgen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fastgen-well-known.yml
- group: other
  href: https://artifacts.apis.io/fastgen/hosts/fastgen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fastgen-hosts.yml
- group: other
  href: https://artifacts.apis.io/fastgen/vendors/fastgen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fastgen-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fastgen/security/fastgen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastgen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fastgen.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fastgen.com/welcome/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fastgen.com/getting-started/first-api-route
- group: auth
  title: ''
  type: Authentication
  url: https://docs.fastgen.com/api-routes/authentication
- group: operate
  title: ''
  type: Support
  url: https://docs.fastgen.com/getting-started/community-help
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.fastgen.com/pricing/overview
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.fastgen.com/llms.txt
- group: start
  title: ''
  type: SignUp
  url: https://app.fastgen.com/signup
created: '2026-12-16'
description: Fastgen is a low-code API and workflow builder with an integrated Postgres database, backed by Y Combinator (W23) and based in New York City. Through a drag-and-drop interface developers build and deploy REST API routes, scheduled (time-based), event-based and email-based workflows, background tasks and user management, using native actions such as custom code, database queries, HTTP and GraphQL requests, file storage and SMTP email alongside integrations with Slack, Stripe, Twilio, SendGrid and other services. API routes can be protected with API tokens and request validation.
image: https://mintcdn.com/organa/IAAgt4Qjpzo5KMmv/logo/light.png
json_schemas:
- name: GetV1MetaUsersMeResponse
  property_count: 6
  slug: fastgen-get-v1-meta-users-me-response
- name: PostAuthSigninRequest
  property_count: 1
  slug: fastgen-post-auth-signin-request
- name: PostAuthSignupRequest
  property_count: 1
  slug: fastgen-post-auth-signup-request
- name: PostAuthUserPasswordResetRequest
  property_count: 2
  slug: fastgen-post-auth-user-password-reset-request
- name: PostAuthUserPasswordResetTokenRequest
  property_count: 1
  slug: fastgen-post-auth-user-password-reset-token-request
- name: PostV1UsersMeNameRequest
  property_count: 2
  slug: fastgen-post-v1-users-me-name-request
jsonld:
- class_count: 7
  name: Fastgen Context
  property_count: 11
  slug: fastgen-context
layout: provider
modified: '2026-12-16'
name: Fastgen
nav: Providers
network: true
overview: 'Fastgen is listed with 1 API on the [APIs.io](https://apis.io/) network: User Management API. Tagged areas include Company, Low-Code, API Builder, Workflow Automation, and Backend-as-a-Service.


  The Fastgen catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fastgen''s developer surface includes authentication, documentation, getting-started guide, support, pricing, signup flow, and 21 more developer resources.'
plans:
- name: Fastgen Plans Pricing
  plan_count: 4
  slug: fastgen-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 6
  name: Fastgen Rate Limits
  slug: fastgen-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Fastgen API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: fastgen-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 15.1
      score: 13.9
      weight: 0.15
    base: 37.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.46
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -12.7
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: falling
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fastgen Authentication
  slug: fastgen-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Fastgen Domain Security
  slug: fastgen-domain-security
  summary_line: DMARC
skill_count: 3
skills:
- name: fastgen-manage-session-and-profile
  slug: fastgen-manage-session-and-profile
  url: https://artifacts.apis.io/fastgen/skills/fastgen-manage-session-and-profile.md
- name: fastgen-reset-password
  slug: fastgen-reset-password
  url: https://artifacts.apis.io/fastgen/skills/fastgen-reset-password.md
- name: fastgen-sign-up-and-verify-email
  slug: fastgen-sign-up-and-verify-email
  url: https://artifacts.apis.io/fastgen/skills/fastgen-sign-up-and-verify-email.md
slug: fastgen
tags:
- Company
- Low-Code
- API Builder
- Workflow Automation
- Backend-as-a-Service
- PostgreSQL
- Developer Tools
website: https://fastgen.com
---
