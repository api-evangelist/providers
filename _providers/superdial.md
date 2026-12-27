---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://robodialer-service-api-9nc4t1p9.uc.gateway.dev
  baseurl_source: declared
  description: 'SuperDial employs Bearer Authentication. Fetch a bearer token using your API Key and API Secret, then pass it as `Authorization: Bearer <token>` on subsequent calls.'
  name: SuperDial Authentication API
  phrasing_intents:
  - id: getV1Auth
    intent: Get a bearer token for API calls
    question: How do I get a short-lived bearer token to call the SuperDial API?
  phrasing_ops: 1
  slug: superdial-authentication-api
- baseURL: https://robodialer-service-api-9nc4t1p9.uc.gateway.dev
  baseurl_source: declared
  description: Endpoints for creating and reading requests (structured data extraction jobs). All non-2xx responses use the uniform `{error, message, [details]}` envelope (see the `ApiError` schema).
  name: SuperDial Requests API
  phrasing_intents:
  - id: postV1Requests
    intent: Submit a request or batch of requests
    question: How do I submit a single request to dial a phone number?
  - id: getV1Requests
    intent: List requests by date or batch
    question: Which requests did my account submit between two dates?
  - id: getV1RequestsByRequestId
    intent: Retrieve a request by ID
    question: What are the details of a specific request?
  phrasing_ops: 3
  slug: superdial-requests-api
- baseURL: https://robodialer-service-api-9nc4t1p9.uc.gateway.dev
  baseurl_source: declared
  description: Discover the schemas provisioned for your account and the required input keys for each. All non-2xx responses use the uniform `{error, message, [details]}` envelope (see the `ApiError` schema).
  name: SuperDial Schemas API
  phrasing_intents:
  - id: getV1Schemas
    intent: List the extraction schemas available to me
    question: Which request types can I extract from my account?
  - id: getV1SchemasBySchemaIdRequiredInputs
    intent: See the required inputs for a schema
    question: What input keys does a given schema need?
  - id: postV1SchemasBySchemaIdRequiredPayerInputs
    intent: Resolve payer-specific inputs for a schema
    question: Which payer-specific fields does a schema need for a particular payer?
  phrasing_ops: 3
  slug: superdial-schemas-api
artifact_total: 13
asyncapis:
- description: ''
  name: Superdial Requests Webhooks
  slug: superdial-requests-webhooks
common:
- group: other
  href: https://artifacts.apis.io/superdial/overlays/superdial-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/superdial-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.superdial.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.superdial.com/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.superdial.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.superdial.com/api-reference/requests/create-a-request
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.superdial.com/guides/creating-a-request
- group: company
  title: ''
  type: Blog
  url: https://www.superdial.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.thesuperbill.com/super-dial-sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.superdial.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.superdial.com/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/thesuperbill.com/trust/yxpg5guedf5rle15cka4ab
- group: auth
  href: https://artifacts.apis.io/superdial/security/superdial-trust-center.yml
  title: ''
  type: Compliance
  url: security/superdial-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/superdial/authentication/superdial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superdial-authentication.yml
- group: design
  href: https://artifacts.apis.io/superdial/conventions/superdial-conventions.yml
  title: ''
  type: Conventions
  url: conventions/superdial-conventions.yml
- group: design
  href: https://artifacts.apis.io/superdial/conventions/superdial-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/superdial-conventions.yml
- group: design
  href: https://artifacts.apis.io/superdial/errors/superdial-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/superdial-problem-types.yml
- group: design
  href: https://artifacts.apis.io/superdial/errors/superdial-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/superdial-error-codes.yml
- group: design
  href: https://artifacts.apis.io/superdial/lifecycle/superdial-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/superdial-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/superdial/sandbox/superdial-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/superdial-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/superdial/plans/superdial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superdial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/superdial/rate-limits/superdial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/superdial-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/superdial/packages/superdial-packages.yml
  title: ''
  type: Packages
  url: packages/superdial-packages.yml
- group: design
  href: https://artifacts.apis.io/superdial/conformance/superdial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superdial-conformance.yml
- group: auth
  href: https://artifacts.apis.io/superdial/security/superdial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superdial-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/superdial/well-known/superdial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superdial-well-known.yml
- group: agent
  href: https://artifacts.apis.io/superdial/llms/superdial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superdial-llms.txt
- group: agent
  href: https://artifacts.apis.io/superdial/mcp/superdial-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/superdial-mcp.yml
- group: build
  href: https://artifacts.apis.io/superdial/mcp/superdial-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/superdial-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/superdial/a2a/superdial-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/superdial-a2a.yml
- group: agent
  href: https://artifacts.apis.io/superdial/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/superdial/terms/superdial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/superdial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/superdial/privacy/superdial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/superdial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/superdial/compliance/superdial-compliance.yml
  title: ''
  type: Attestations
  url: compliance/superdial-compliance.yml
- group: other
  href: https://artifacts.apis.io/superdial/eligibility/superdial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/superdial-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/superdial/data-license/superdial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/superdial-data-license.yml
created: '2026-08-29'
description: 'SuperDial builds voice AI agents that automate high-friction administrative phone calls in healthcare revenue cycle management. Its agents place outbound calls from providers, billing teams and RCM companies to insurance payers — navigating IVR phone trees, holding, and conducting live conversations with payer representatives — and return structured, auditable results. Common workflows include benefits verification, prior authorization, claim status, provider data validation, and credentialing and enrollment outreach. The SuperDial API exposes this as an asynchronous job API: a client submits a "request" against an account-provisioned schema, SuperDial fulfills it across digital and phone modalities, and delivers the structured result by signed webhook or polling. Founded in 2021 in San Francisco as SuperBill by Stanford classmates Sam Schwager and Harrison Caruthers, the company raised a $15M Series A led by SignalFire in 2025.'
finops:
- has_sources: true
  method: derived
  name: SuperDial Finops
  primary_unit: ''
  service_category: ''
  slug: superdial-finops
  template: true
image: https://cdn.prod.website-files.com/6a295c5ee7351e54c6d2a237/6a66f67df4c11ba71463b5e3_OG%20Superdial%20v2.png
layout: provider
mcp_servers:
- description: 'SuperDial publishes a hosted, remote MCP server on its documentation host. It answers an anonymous `tools/list` and exposes three tools. IMPORTANT: this is a DOCUMENTATION MCP server (Mintlify-hosted)'
  name: SuperDial API Documentation MCP Server
  slug: superdial-api-documentation-mcp-server
modified: '2026-08-29'
name: SuperDial
nav: Providers
network: true
overview: 'SuperDial publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Authentication API, Requests API, and Schemas API. Tagged areas include Company, Healthcare, Revenue Cycle Management, Voice AI, and Insurance.


  The SuperDial catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SuperDial''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, authentication, sandbox, and 28 more developer resources.'
plans:
- name: SuperDial Plans Pricing
  plan_count: 0
  slug: superdial-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: SuperDial Rate Limits
  slug: superdial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: SuperDial API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 3
  slug: superdial-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 16.6
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.5
  coverage:
    artifact_dirs: 37
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 58.8
    developer_ergonomics: 65.1
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 47.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/superdial/superdial-2026-09-02T161224.png
security:
- kind: authentication
  name: SuperDial Authentication
  slug: superdial-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: SuperDial Domain Security
  slug: superdial-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: SuperDial Trust Center
  slug: superdial-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: Super Dial
  slug: superdial-super-dial
  url: https://artifacts.apis.io/superdial/skills/superdial-super-dial.md
slug: superdial
tags:
- Company
- Healthcare
- Revenue Cycle Management
- Voice AI
- Insurance
- Artificial Intelligence
- Claims
- Prior Authorization
- Benefits Verification
- Automation
- A2A
website: https://www.superdial.com/
---
