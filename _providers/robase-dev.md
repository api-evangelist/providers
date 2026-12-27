---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: robase-dev Agentic Access
  operation_count: 9
  slug: robase-dev-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.robase.dev
  baseurl_source: declared
  description: Account endpoints used by the web app. Not part of the public SMS API.
  name: robase-dev Dashboard API
  phrasing_intents:
  - id: signupAccount
    intent: Sign up a new dashboard account
    question: How do I create a new account in the dashboard?
  - id: resendEmailVerification
    intent: Resend an email verification code
    question: Can I get a new verification code sent to my email?
  phrasing_ops: 2
  slug: robase-dev-dashboard-api
- baseURL: https://api.robase.dev
  baseurl_source: declared
  description: Generate, deliver and verify one-time passwords.
  name: robase-dev OTP API
  phrasing_intents:
  - id: sendOTP
    intent: Send a one-time password to a phone number
    question: How do I send a one-time password to a user's phone number?
  - id: verifyOTP
    intent: Verify an OTP code
    question: How do I check whether the code a user typed is correct?
  - id: getOTP
    intent: Get the status of an OTP
    question: Has the OTP been delivered to the user yet?
  phrasing_ops: 3
  slug: robase-dev-otp-api
- baseURL: https://api.robase.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Send arbitrary transactional messages.
  name: robase-dev SMS API
  phrasing_intents:
  - id: sendSMS
    intent: Send a transactional SMS
    question: How do I send a text message to a customer's phone number?
  - id: getSMS
    intent: Check a transactional SMS status
    question: Has the transactional SMS I sent been delivered?
  - id: getPricing
    intent: Get SMS pricing
    question: How much does sending an SMS to each country cost?
  phrasing_ops: 3
  slug: robase-dev-sms-api
- baseURL: https://api.robase.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Unauthenticated operational endpoints.
  name: robase-dev System API
  phrasing_intents:
  - id: health
    intent: Check the SMS OTP service is up
    question: Is the SMS OTP API up and serving traffic right now?
  phrasing_ops: 1
  slug: robase-dev-system-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/robase-dev/capabilities/robase-dev-capability-edges.yml
  title: robase-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/robase-dev-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://robase.dev/pricing
- group: agent
  href: https://artifacts.apis.io/robase-dev/agentic-access/robase-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/robase-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/robase-dev/rate-limits/robase-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/robase-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/robase-dev/rules/robase-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/robase-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/robase-dev/json-ld/robase-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/robase-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/robase-dev/vocabulary/robase-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/robase-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/robase-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/robase-dev/data-model/robase-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/robase-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/robase-dev/conventions/robase-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/robase-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/robase-dev/conventions/robase-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/robase-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/robase-dev/authentication/robase-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/robase-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/robase-dev/scopes/robase-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/robase-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/robase-dev/lifecycle/robase-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/robase-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/robase-dev/errors/robase-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/robase-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/robase-dev/conformance/robase-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/robase-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/robase-dev/llms/robase-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/robase-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/robase-dev/a2a/robase-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/robase-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/robase-dev/mcp/robase-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/robase-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/robase-dev/mcp/robase-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/robase-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/robase-dev/well-known/robase-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/robase-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/robase-dev/hosts/robase-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/robase-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/robase-dev/vendors/robase-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/robase-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/robase-dev/packages/robase-dev-packages.yml
  title: ''
  type: Packages
  url: packages/robase-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://robase.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://robase.dev/app/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.robase.dev/
- group: auth
  title: ''
  type: Security
  url: https://robase.dev/security
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@robasedev/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://robase.dev/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://robase.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://robase.dev/blog
- group: start
  title: ''
  type: SignUp
  url: https://robase.dev/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.robase.dev/quickstart
- group: auth
  href: https://artifacts.apis.io/robase-dev/security/robase-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robase-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://robase.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.robase.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.robase.dev/api-reference/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mantissatech
- group: commercial
  href: https://artifacts.apis.io/robase-dev/terms/robase-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/robase-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/robase-dev/privacy/robase-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/robase-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/robase-dev/eligibility/robase-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/robase-dev-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.robase.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.robase.dev/.well-known/skills/index.json
created: '2026-10-31'
description: Robase provides SMS OTP and transactional SMS services across Africa, enabling developers to integrate one‑time password verification and bulk messaging via a simple REST API. The platform offers prepaid credits, automatic failover across six markets (Nigeria, Kenya, Ghana, South Africa, etc.), and SDKs for Node.js, Go, and PHP. With a focus on reliability and low latency, Robase helps businesses secure user authentication and send transactional communications at scale.
image: https://mintcdn.com/kivatechnologies/k2GghN5nZfu1eiOu/logo/light.svg?fit=max&auto=format&n=k2GghN5nZfu1eiOu&q=85&s=193f7e31495ddf41cd16f40f06effd2b
json_schemas:
- name: OTPDetails
  property_count: 21
  slug: robase-dev-otpdetails
- name: ResendVerificationResponse
  property_count: 2
  slug: robase-dev-resend-verification-response
- name: SendOTPRequest
  property_count: 6
  slug: robase-dev-send-otprequest
- name: SendOTPResponse
  property_count: 9
  slug: robase-dev-send-otpresponse
- name: SendSMSRequest
  property_count: 3
  slug: robase-dev-send-smsrequest
- name: SendSMSResponse
  property_count: 9
  slug: robase-dev-send-smsresponse
- name: SignupResponse
  property_count: 5
  slug: robase-dev-signup-response
- name: SMSDetails
  property_count: 9
  slug: robase-dev-smsdetails
jsonld:
- class_count: 20
  name: Robase Dev Context
  property_count: 59
  slug: robase-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.robase.dev.
  name: robase-dev MCP Server
  slug: robase-dev-mcp-yml
modified: '2026-10-31'
name: robase-dev
nav: Providers
network: true
overview: 'robase-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Dashboard API, OTP API, SMS API, and 1 more. Tagged areas include SMS, OTP, Africa, Messaging, and Communications.


  The robase-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  robase-dev''s developer surface includes pricing, authentication, support, changelog, engineering blog, signup flow, getting-started guide, and 37 more developer resources.'
random_paper: 0
rate_limits:
- limit_count: 8
  name: robase-dev Rate Limits
  slug: robase-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: robase-dev API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: robase-dev-rules
scopes:
- name: robase-dev Scopes
  scope_count: 5
  slug: robase-dev-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.25
      facet: regulatory
      mean: 20.4
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.66
  coverage:
    artifact_dirs: 39
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/robase-dev/robase-dev-2026-11-03T142347.png
security:
- kind: authentication
  name: robase-dev Authentication
  slug: robase-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: robase-dev Domain Security
  slug: robase-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: robase-dev-otp-skill
  slug: robase-dev-otp-skill
  url: https://artifacts.apis.io/robase-dev/skills/robase-dev-otp-skill.md
slug: robase-dev
tags:
- SMS
- OTP
- Africa
- Messaging
- Communications
website: https://robase.dev/
---
