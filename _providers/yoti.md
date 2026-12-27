---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Yoti Agentic Access
  operation_count: 7
  slug: yoti-agentic-access
  summary_line: 7 operations · 6 acting
api_count: 7
apis:
- description: Yoti Age Verification API provides endpoints to verify a user's age and identity.
  name: Age Verification API
  slug: age-verification-api
- baseURL: https://auth.api.yoti.com
  baseurl_source: declared
  description: The Accounts API from Yoti — 1 operation(s) for accounts.
  name: Yoti Accounts API
  phrasing_intents:
  - id: post_accounts_accountid_moderations
    intent: Request moderation of a resource
    question: How do I get a resource uploaded to an account reviewed by a moderator?
  phrasing_ops: 1
  slug: yoti-accounts-api
- baseURL: https://auth.api.yoti.com
  baseurl_source: declared
  description: The Ai API from Yoti — 1 operation(s) for ai.
  name: Yoti AI API
  phrasing_intents:
  - id: post_ai_v1_v1id
    intent: Estimate a face's age
    question: Can I estimate a person's age from a photo?
  phrasing_ops: 1
  slug: yoti-ai-api
- baseURL: https://auth.api.yoti.com
  baseurl_source: declared
  description: The Oauth API from Yoti — 1 operation(s) for oauth.
  name: Yoti OAuth API
  phrasing_intents:
  - id: post_v1_oauth_token
    intent: Exchange an OAuth code for a token
    question: How do I exchange an OAuth authorization code for a token?
  phrasing_ops: 1
  slug: yoti-oauth-api
- baseURL: https://auth.api.yoti.com
  baseurl_source: declared
  description: The Path API from Yoti — 1 operation(s) for path.
  name: Yoti Path API
  phrasing_intents:
  - id: post_path_to_resource
    intent: Send a path to a resource
    question: How do I send a path to a resource?
  phrasing_ops: 1
  slug: yoti-path-api
- baseURL: https://auth.api.yoti.com
  baseurl_source: declared
  description: The Poa API from Yoti — 1 operation(s) for poa.
  name: Yoti Poa API
  phrasing_intents:
  - id: post_poa_v1_verify
    intent: Verify a Proof of Age QR code
    question: How do I check whether a customer is over 18 using their Proof of Age QR code?
  phrasing_ops: 1
  slug: yoti-poa-api
- baseURL: https://auth.api.yoti.com
  baseurl_source: declared
  description: The Sessions API from Yoti — 2 operation(s) for sessions.
  name: Yoti Sessions API
  phrasing_intents:
  - id: post_api_v1_sessions
    intent: Create a session for a consumer
    question: How do I create a session so a consumer can start a verification?
  - id: get_api_v1_sessions_sessionid
    intent: Get a session
    question: How do I check the status of a session I created?
  phrasing_ops: 2
  slug: yoti-sessions-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/yoti/agentic-access/yoti-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yoti-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yoti/well-known/yoti-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yoti-status-security.txt
- group: design
  href: https://artifacts.apis.io/yoti/rules/yoti-rules.yml
  title: ''
  type: Spectral
  url: rules/yoti-rules.yml
- group: design
  href: https://artifacts.apis.io/yoti/json-ld/yoti-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/yoti-context.jsonld
- group: design
  href: https://artifacts.apis.io/yoti/vocabulary/yoti-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yoti-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/yoti/data-model/yoti-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yoti-data-model.yml
- group: start
  href: https://artifacts.apis.io/yoti/sandbox/yoti-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/yoti-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.yoti.com/security/
- group: auth
  href: https://artifacts.apis.io/yoti/authentication/yoti-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yoti-authentication.yml
- group: design
  href: https://artifacts.apis.io/yoti/conformance/yoti-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yoti-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yoti/llms/yoti-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yoti-llms.txt
- group: agent
  href: https://artifacts.apis.io/yoti/mcp/yoti-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yoti-mcp.yml
- group: agent
  href: https://artifacts.apis.io/yoti/well-known/yoti-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yoti-well-known.yml
- group: other
  href: https://artifacts.apis.io/yoti/hosts/yoti-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yoti-hosts.yml
- group: other
  href: https://artifacts.apis.io/yoti/vendors/yoti-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yoti-vendors.yml
- group: build
  href: https://artifacts.apis.io/yoti/packages/yoti-packages.yml
  title: ''
  type: SDKs
  url: packages/yoti-packages.yml
- group: build
  href: https://artifacts.apis.io/yoti/packages/yoti-packages.yml
  title: ''
  type: Packages
  url: packages/yoti-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.yoti.com/
- group: auth
  title: ''
  type: Security
  url: https://www.yoti.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.yoti.com/press/
- group: auth
  href: https://artifacts.apis.io/yoti/scopes/yoti-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/yoti-scopes.yml
- group: auth
  href: https://artifacts.apis.io/yoti/security/yoti-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/yoti-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/yoti/security/yoti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yoti-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.yoti.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.yoti.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.yoti.com
- group: docs
  title: ''
  type: APIReference
  url: https://developers.yoti.com
- group: operate
  title: ''
  type: Support
  url: https://support.yoti.com/get-in-touch
- group: company
  title: ''
  type: Blog
  url: https://www.yoti.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.yoti.com/contact/business/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yoti.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yoti.com/privacy
- group: other
  href: https://artifacts.apis.io/yoti/privacy/yoti-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yoti-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yoti/compliance/yoti-compliance.yml
  title: ''
  type: Attestations
  url: compliance/yoti-compliance.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://developers.yoti.com/mcp
  - status: 403
    url: https://cdn.aws.yoti.com/mcp
  - status: 200
    url: https://www.yoti.com
  reason: no-developer-program
  state: none
created: '2026-10-14'
description: Yoti provides a digital identity platform that enables businesses to verify users, issue digital ID wallets, and comply with age verification, KYC, and AML regulations. Their APIs cover identity verification, age checks, digital signatures, and trust services, supporting web, mobile, and in‑branch integrations across multiple languages and SDKs.
image: https://cdn.aws.yoti.com/wp-content/uploads/Yoti-site-image_1200x675.jpg
json_schemas:
- name: PostAccountsAccountidModerationsRequest
  property_count: 15
  slug: yoti-post-accounts-accountid-moderations-request
- name: PostAiV1V1IdRequest
  property_count: 4
  slug: yoti-post-ai-v1-v1-id-request
- name: PostApiV1SessionsRequest
  property_count: 1
  slug: yoti-post-api-v1-sessions-request
- name: PostApiV1SessionsResponse
  property_count: 4
  slug: yoti-post-api-v1-sessions-response
- name: PostPoaV1VerifyRequest
  property_count: 6
  slug: yoti-post-poa-v1-verify-request
- name: PostPoaV1VerifyResponse
  property_count: 5
  slug: yoti-post-poa-v1-verify-response
jsonld:
- class_count: 9
  name: Yoti Context
  property_count: 31
  slug: yoti-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.yoti.com.
  name: Yoti MCP Server
  slug: yoti-mcp-yml
modified: '2026-10-14'
name: Yoti
nav: Providers
network: true
overview: 'Yoti is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Accounts API, AI API, OAuth API, and 4 more. Tagged areas include Company, Identity, Verification, DigitalID, and SDK.


  The Yoti catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Yoti''s developer surface includes sandbox, authentication, documentation, API reference, support, engineering blog, signup flow, and 27 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Yoti API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: yoti-rules
scopes:
- name: Yoti Scopes
  scope_count: 2
  slug: yoti-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.54
  coverage:
    artifact_dirs: 28
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 29.4
    developer_ergonomics: 58.1
    discoverability: 83.3
    operational_transparency: 23.8
  previous_composite: 47.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/yoti/yoti-2026-11-03T150335.png
security:
- kind: authentication
  name: Yoti Authentication
  slug: yoti-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Yoti Domain Security
  slug: yoti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Yoti Trust Center
  slug: yoti-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: yoti
tags:
- Company
- Identity
- Verification
- DigitalID
- SDK
website: https://www.yoti.com
---
