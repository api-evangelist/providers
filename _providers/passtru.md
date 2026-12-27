---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Passtru Agentic Access
  operation_count: 11
  slug: passtru-agentic-access
  summary_line: 11 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.passtru.io/api/v1/public
  baseurl_source: declared
  description: The Passtru Public Developer API lets a relying party's trusted backend manage its Passtru apps and credentials, create, list, read and cancel hosted identity verification sessions, send and replay si
  name: Passtru Public Developer API
  slug: passtru-public-developer-api
artifact_total: 24
asyncapis:
- description: ''
  name: Passtru Webhooks Docs
  slug: passtru-webhooks-docs
common:
- group: agent
  href: https://artifacts.apis.io/passtru/agentic-access/passtru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/passtru-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/passtru/rules/passtru-rules.yml
  title: ''
  type: Spectral
  url: rules/passtru-rules.yml
- group: design
  href: https://artifacts.apis.io/passtru/json-ld/passtru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/passtru-context.jsonld
- group: design
  href: https://artifacts.apis.io/passtru/vocabulary/passtru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/passtru-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/passtru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/passtru/asyncapi/passtru-webhooks-docs.yml
  title: ''
  type: Webhooks
  url: asyncapi/passtru-webhooks-docs.yml
- group: design
  href: https://artifacts.apis.io/passtru/data-model/passtru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/passtru-data-model.yml
- group: design
  href: https://artifacts.apis.io/passtru/conventions/passtru-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/passtru-conventions.yml
- group: design
  href: https://artifacts.apis.io/passtru/conventions/passtru-conventions.yml
  title: ''
  type: Conventions
  url: conventions/passtru-conventions.yml
- group: design
  href: https://artifacts.apis.io/passtru/lifecycle/passtru-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/passtru-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/passtru/errors/passtru-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/passtru-error-codes.yml
- group: design
  href: https://artifacts.apis.io/passtru/errors/passtru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/passtru-problem-types.yml
- group: design
  href: https://artifacts.apis.io/passtru/conformance/passtru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/passtru-conformance.yml
- group: build
  href: https://artifacts.apis.io/passtru/packages/passtru-packages.yml
  title: ''
  type: SDKs
  url: packages/passtru-packages.yml
- group: build
  href: https://artifacts.apis.io/passtru/packages/passtru-packages.yml
  title: ''
  type: Packages
  url: packages/passtru-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.passtru.io/status/status
- group: auth
  href: https://artifacts.apis.io/passtru/authentication/passtru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/passtru-authentication.yml
- group: agent
  href: https://artifacts.apis.io/passtru/llms/passtru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/passtru-llms.txt
- group: other
  href: https://artifacts.apis.io/passtru/hosts/passtru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/passtru-hosts.yml
- group: other
  href: https://artifacts.apis.io/passtru/vendors/passtru-vendors.yml
  title: ''
  type: Vendors
  url: vendors/passtru-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://passtru.io/en/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://passtru.io/en/company/contact
- group: start
  title: ''
  type: Login
  url: https://passtru.io/en/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://passtru.io/en/developers/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://passtru.io/en/developers/public-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://passtru.io/en/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/passtru
- group: auth
  href: https://artifacts.apis.io/passtru/security/passtru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/passtru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://passtru.io
- group: docs
  title: ''
  type: Documentation
  url: https://passtru.io/en/developers
- group: other
  href: https://artifacts.apis.io/passtru/privacy/passtru-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/passtru-privacy-policy.yml
created: '2026-10-21'
description: Passtru provides identity verification services that enable users to prove who they are once and share only the necessary proof with services. It supports age verification, KYC, document verification, and sanctions screening through standard OIDC flows, public APIs, SDK helpers, signed webhooks, and receipt-aware verification flows. The platform offers developer documentation, integration guides, and resources for businesses and agents to implement secure identity proofing.
image: https://passtru.io/og-image.png
json_schemas:
- name: CredentialRevealResponse
  property_count: 7
  slug: passtru-credential-reveal-response
- name: GetOauthV2KeysResponse
  property_count: 1
  slug: passtru-get-oauth-v2-keys-response
- name: GetOidcV1UserinfoResponse
  property_count: 5
  slug: passtru-get-oidc-v1-userinfo-response
- name: GetWellKnownOpenidConfigurationResponse
  property_count: 13
  slug: passtru-get-well-known-openid-configuration-response
- name: PasstruAppCreateRequest
  property_count: 10
  slug: passtru-passtru-app-create-request
- name: PasstruAppCreateResponse
  property_count: 6
  slug: passtru-passtru-app-create-response
- name: PasstruApp
  property_count: 18
  slug: passtru-passtru-app
- name: PostApiV1PublicAppsApp123SessionsRequest
  property_count: 7
  slug: passtru-post-api-v1-public-apps-app123-sessions-request
- name: PostOauthV2RevokeResponse
  property_count: 1
  slug: passtru-post-oauth-v2-revoke-response
- name: PostOauthV2TokenResponse
  property_count: 5
  slug: passtru-post-oauth-v2-token-response
- name: VerificationSessionCreateRequest
  property_count: 8
  slug: passtru-verification-session-create-request
- name: VerificationSession
  property_count: 20
  slug: passtru-verification-session
jsonld:
- class_count: 32
  name: Passtru Context
  property_count: 122
  slug: passtru-context
layout: provider
modified: '2026-12-03'
name: Passtru
nav: Providers
network: true
overview: 'Passtru publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public Developer API. Tagged areas include Identity Verification, Age Verification, KYC, Document Verification, and Sanctions Screening.


  The Passtru catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Passtru''s developer surface includes authentication, support, getting-started guide, API reference, documentation, and 26 more developer resources.'
plans:
- name: Passtru Plans Pricing
  plan_count: 0
  slug: passtru-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Passtru Rate Limits
  slug: passtru-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Passtru API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 1
  slug: passtru-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.16
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 56.9
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 44.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/passtru/passtru-2026-11-03T140948.png
security:
- kind: authentication
  name: Passtru Authentication
  slug: passtru-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Passtru Domain Security
  slug: passtru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: passtru-hosted-verification-session
  slug: passtru-hosted-verification-session
  url: https://artifacts.apis.io/passtru/skills/passtru-hosted-verification-session.md
- name: identity-verification
  slug: passtru-identity-verification
  url: https://artifacts.apis.io/passtru/skills/passtru-identity-verification.md
- name: passtru-webhook-testing
  slug: passtru-webhook-testing
  url: https://artifacts.apis.io/passtru/skills/passtru-webhook-testing.md
slug: passtru
tags:
- Identity Verification
- Age Verification
- KYC
- Document Verification
- Sanctions Screening
website: https://passtru.io
---
