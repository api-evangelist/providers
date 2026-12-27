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
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 427
  human_in_the_loop: 38
  name: The Bridge Agentic Access
  operation_count: 744
  slug: thebridge-dev-agentic-access
  summary_line: 744 operations · 427 acting · 38 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.thebridge.dev
  baseurl_source: declared
  description: The account API from The Bridge — 254 operation(s) for account.
  name: The Bridge Account API
  slug: thebridge-dev-account-api
- baseURL: https://api.thebridge.dev
  baseurl_source: declared
  description: The admin API from The Bridge — 28 operation(s) for admin.
  name: The Bridge Admin API
  slug: thebridge-dev-admin-api
- baseURL: https://api.thebridge.dev
  baseurl_source: declared
  description: The auth API from The Bridge — 160 operation(s) for auth.
  name: The Bridge Auth API
  slug: thebridge-dev-auth-api
- baseURL: https://api.thebridge.dev
  baseurl_source: declared
  description: The auth-federation API from The Bridge — 54 operation(s) for auth-federation.
  name: The Bridge Auth Federation API
  slug: thebridge-dev-auth-federation-api
- baseURL: https://api.thebridge.dev
  baseurl_source: declared
  description: The cli-workspace API from The Bridge — 4 operation(s) for cli-workspace.
  name: The Bridge Cli Workspace API
  slug: thebridge-dev-cli-workspace-api
- baseURL: https://api.thebridge.dev
  baseurl_source: declared
  description: The cloud-views API from The Bridge — 12 operation(s) for cloud-views.
  name: The Bridge Cloud Views API
  slug: thebridge-dev-cloud-views-api
- baseURL: https://api.thebridge.dev
  baseurl_source: declared
  description: The EvalEvents API from The Bridge — 3 operation(s) for evalevents.
  name: The Bridge Eval Events API
  slug: thebridge-dev-evalevents-api
- baseURL: https://api.thebridge.dev
  baseurl_source: declared
  description: The event-log API from The Bridge — 12 operation(s) for event-log.
  name: The Bridge Event Log API
  slug: thebridge-dev-event-log-api
- baseURL: https://api.thebridge.dev
  baseurl_source: declared
  description: The internal API from The Bridge — 102 operation(s) for internal.
  name: The Bridge Internal API
  slug: thebridge-dev-internal-api
- baseURL: https://api.thebridge.dev
  baseurl_source: declared
  description: The mcp API from The Bridge — 13 operation(s) for mcp.
  name: The Bridge MCP API
  slug: thebridge-dev-mcp-api
- baseURL: https://api.thebridge.dev
  baseurl_source: declared
  description: The realtime API from The Bridge — 6 operation(s) for realtime.
  name: The Bridge Realtime API
  slug: thebridge-dev-realtime-api
- baseURL: https://api.thebridge.dev
  baseurl_source: declared
  description: The session API from The Bridge — 2 operation(s) for session.
  name: The Bridge Session API
  slug: thebridge-dev-session-api
- baseURL: https://api.thebridge.dev
  baseurl_source: declared
  description: The tracking API from The Bridge — 6 operation(s) for tracking.
  name: The Bridge Tracking API
  slug: thebridge-dev-tracking-api
artifact_total: 32
asyncapis:
- description: ''
  name: Thebridge Dev Webhooks
  slug: thebridge-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/thebridge-dev/capabilities/thebridge-dev-capability-edges.yml
  title: The Bridge Business Capability Map
  type: CapabilityMap
  url: capabilities/thebridge-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/thebridge-dev/agentic-access/thebridge-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thebridge-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/thebridge-dev/plans/thebridge-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thebridge-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thebridge-dev/rules/thebridge-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/thebridge-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/thebridge-dev/json-ld/thebridge-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thebridge-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/thebridge-dev/vocabulary/thebridge-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thebridge-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/thebridge-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thebridge-dev/asyncapi/thebridge-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/thebridge-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/thebridge-dev/data-model/thebridge-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thebridge-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/thebridge-dev/conventions/thebridge-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/thebridge-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/thebridge-dev/conventions/thebridge-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thebridge-dev-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://thebridge.dev/security
- group: auth
  href: https://artifacts.apis.io/thebridge-dev/authentication/thebridge-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thebridge-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/thebridge-dev/errors/thebridge-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thebridge-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thebridge-dev/conformance/thebridge-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thebridge-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thebridge-dev/llms/thebridge-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thebridge-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/thebridge-dev/well-known/thebridge-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thebridge-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/thebridge-dev/hosts/thebridge-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thebridge-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/thebridge-dev/vendors/thebridge-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thebridge-dev-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://api.thebridge.dev/auth/url/signup/606b3215efbe6b0008aee09d?redirect_uri=https%3A%2F%2Fapp.thebridge.dev%2Fauth%2Foauth-callback
- group: docs
  title: ''
  type: APIReference
  url: https://thebridge.dev/docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://thebridge.dev/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/thebridge-dev/security/thebridge-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/thebridge-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/thebridge-dev/security/thebridge-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thebridge-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thebridge-dev/security/thebridge-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thebridge-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thebridge.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://thebridge.dev/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://thebridge.dev/identity
- group: commercial
  title: ''
  type: Pricing
  url: https://thebridge.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thebridge.dev/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thebridge.dev/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://thebridge.dev/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thebridgedev
created: '2026-11-26'
description: The Bridge is an all‑in‑one developer platform that provides authentication, payments, subscriptions, and feature flags on a single user model. It enables developers to add these capabilities quickly, reducing time‑to‑market and simplifying backend integration. The service offers a plug‑and‑play solution with comprehensive documentation and SDKs for multiple languages, aiming to streamline product development for SaaS applications.
image: https://thebridge.dev/og/default_og.png
json_schemas:
- name: AppConfigResponseDto
  property_count: 42
  slug: thebridge-dev-app-config-response-dto
- name: CreateTenantRequestDto
  property_count: 10
  slug: thebridge-dev-create-tenant-request-dto
- name: GetAppResponseDto
  property_count: 38
  slug: thebridge-dev-get-app-response-dto
- name: StoreAttributionDto
  property_count: 16
  slug: thebridge-dev-store-attribution-dto
- name: TenantUserResponseDto
  property_count: 17
  slug: thebridge-dev-tenant-user-response-dto
- name: UpdateAppRequestDto
  property_count: 33
  slug: thebridge-dev-update-app-request-dto
jsonld:
- class_count: 79
  name: Thebridge Dev Context
  property_count: 223
  slug: thebridge-dev-context
layout: provider
modified: '2026-11-26'
name: The Bridge
nav: Providers
network: true
overview: 'The Bridge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Admin API, Auth API, and 10 more. Tagged areas include Company, Authentication, Payments, Subscription, and Feature Flags.


  The The Bridge catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  The Bridge''s developer surface includes authentication, signup flow, API reference, getting-started guide, documentation, pricing, and 27 more developer resources.'
plans:
- name: The Bridge Plans Pricing
  plan_count: 3
  slug: thebridge-dev-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: The Bridge API Rules
  rule_count: 39
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 4
  slug: thebridge-dev-rules
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 19.5
      score: 31.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.58
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: The Bridge Authentication
  slug: thebridge-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: The Bridge Domain Security
  slug: thebridge-dev-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: The Bridge Vulnerability Disclosure
  slug: thebridge-dev-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: The Bridge Trust Center
  slug: thebridge-dev-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 4
skills:
- name: thebridge-dev-create-playwright-test-account
  slug: thebridge-dev-create-playwright-test-account
  url: https://artifacts.apis.io/thebridge-dev/skills/thebridge-dev-create-playwright-test-account.md
- name: thebridge-dev-enqueue-and-query-event-log
  slug: thebridge-dev-enqueue-and-query-event-log
  url: https://artifacts.apis.io/thebridge-dev/skills/thebridge-dev-enqueue-and-query-event-log.md
- name: thebridge-dev-mcp-authenticated-request
  slug: thebridge-dev-mcp-authenticated-request
  url: https://artifacts.apis.io/thebridge-dev/skills/thebridge-dev-mcp-authenticated-request.md
- name: thebridge-dev-tracking-self-report
  slug: thebridge-dev-tracking-self-report
  url: https://artifacts.apis.io/thebridge-dev/skills/thebridge-dev-tracking-self-report.md
slug: thebridge-dev
tags:
- Company
- Authentication
- Payments
- Subscription
- Feature Flags
- Developer Platform
website: https://thebridge.dev/
---
