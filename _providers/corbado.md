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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Corbado Agentic Access
  operation_count: 29
  slug: corbado-agentic-access
  summary_line: 29 operations · 20 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://backendapi.corbado.io/v2
  baseurl_source: declared
  description: Project data exports and download links.
  name: Corbado Exports API
  slug: corbado-exports-api
- baseURL: https://backendapi.corbado.io/v2
  baseurl_source: declared
  description: Manage login identifiers (email, phone, username) attached to a user.
  name: Corbado Identifiers API
  slug: corbado-identifiers-api
- baseURL: https://backendapi.corbado.io/v2
  baseurl_source: declared
  description: Record and query passkey lifecycle events for a user.
  name: Corbado PasskeyEvents API
  slug: corbado-passkeyevents-api
- baseURL: https://backendapi.corbado.io/v2
  baseurl_source: declared
  description: WebAuthn passkey registration and login ceremonies and verification.
  name: Corbado Passkeys API
  slug: corbado-passkeys-api
- baseURL: https://backendapi.corbado.io/v2
  baseurl_source: declared
  description: List and revoke authenticated sessions.
  name: Corbado Sessions API
  slug: corbado-sessions-api
- baseURL: https://backendapi.corbado.io/v2
  baseurl_source: declared
  description: Create and manage end users and their social logins and credentials.
  name: Corbado Users API
  slug: corbado-users-api
- baseURL: https://backendapi.corbado.io/v2
  baseurl_source: declared
  description: Short-lived tokens authorizing Corbado Connect frontend flows.
  name: Corbado Connect Tokens API
  slug: corbado-connect-tokens-api
artifact_total: 56
asyncapis:
- description: ''
  name: Corbado Webhooks
  slug: corbado-webhooks
collections:
- collection_type: open
  name: Corbado Backend ConnectTokens API
  slug: open-corbado-connecttokens-api
- collection_type: open
  name: Corbado Backend ConnectTokens Exports API
  slug: open-corbado-exports-api
- collection_type: open
  name: Corbado Backend ConnectTokens Identifiers API
  slug: open-corbado-identifiers-api
- collection_type: open
  name: Corbado Backend ConnectTokens PasskeyEvents API
  slug: open-corbado-passkeyevents-api
- collection_type: open
  name: Corbado Backend ConnectTokens Passkeys API
  slug: open-corbado-passkeys-api
- collection_type: open
  name: Corbado Backend ConnectTokens Sessions API
  slug: open-corbado-sessions-api
- collection_type: open
  name: Corbado Backend ConnectTokens Users API
  slug: open-corbado-users-api
- collection_type: open
  name: Corbado Backend API
  slug: open-corbado
common:
- group: design
  href: https://artifacts.apis.io/corbado/asyncapi/corbado-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/corbado-webhooks.yml
- group: design
  href: https://artifacts.apis.io/corbado/rules/corbado-rules.yml
  title: ''
  type: Spectral
  url: rules/corbado-rules.yml
- group: design
  href: https://artifacts.apis.io/corbado/json-ld/corbado-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/corbado-context.jsonld
- group: design
  href: https://artifacts.apis.io/corbado/vocabulary/corbado-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/corbado-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/corbado/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/corbado/data-model/corbado-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corbado-data-model.yml
- group: design
  href: https://artifacts.apis.io/corbado/conventions/corbado-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corbado-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.corbado.com/
- group: design
  href: https://artifacts.apis.io/corbado/errors/corbado-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corbado-problem-types.yml
- group: design
  href: https://artifacts.apis.io/corbado/conformance/corbado-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corbado-conformance.yml
- group: agent
  href: https://artifacts.apis.io/corbado/llms/corbado-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corbado-llms.txt
- group: other
  href: https://artifacts.apis.io/corbado/a2a/corbado-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/corbado-a2a.yml
- group: agent
  href: https://artifacts.apis.io/corbado/well-known/corbado-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corbado-well-known.yml
- group: other
  href: https://artifacts.apis.io/corbado/hosts/corbado-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corbado-hosts.yml
- group: build
  href: https://artifacts.apis.io/corbado/integrations/corbado-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/corbado-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/corbado/vendors/corbado-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corbado-vendors.yml
- group: build
  href: https://artifacts.apis.io/corbado/packages/corbado-packages.yml
  title: ''
  type: SDKs
  url: packages/corbado-packages.yml
- group: build
  href: https://artifacts.apis.io/corbado/packages/corbado-packages.yml
  title: ''
  type: Packages
  url: packages/corbado-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.corbado.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.corbado.com/observe/sign-up-and-recovery
- group: auth
  title: ''
  type: Security
  url: https://www.corbado.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corbado.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.corbado.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.corbado.com/corbado-connect/overview/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.corbado.com/api-reference/overview
- group: other
  href: https://artifacts.apis.io/corbado/capabilities/corbado-capability-edges.yml
  title: Corbado Business Capability Map
  type: CapabilityMap
  url: capabilities/corbado-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/corbado/agentic-access/corbado-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/corbado-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/corbado/security/corbado-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/corbado-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/corbado/security/corbado-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/corbado-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/corbado/security/corbado-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corbado-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/corbado/authentication/corbado-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corbado-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/corbado
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/corbado
- group: company
  title: ''
  type: Website
  url: https://www.corbado.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.corbado.com
- group: commercial
  href: https://artifacts.apis.io/corbado/plans/corbado-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corbado-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/corbado/rate-limits/corbado-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corbado-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corbado/finops/corbado-finops.yml
  title: ''
  type: FinOps
  url: finops/corbado-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.corbado.com/blog
- group: other
  href: https://artifacts.apis.io/corbado/compliance/corbado-compliance.yml
  title: ''
  type: Attestations
  url: compliance/corbado-compliance.yml
created: '2026-06-20'
description: Corbado is a passkey-first authentication platform that helps companies add WebAuthn passkeys to their products. The Corbado Backend API manages users, login identifiers, sessions, passkeys/credentials, and connect tokens, while passkey intelligence and analytics surface readiness, adoption, and per-user debugging for passwordless rollouts.
finops:
- has_sources: true
  method: generated
  name: Corbado Finops
  primary_unit: ''
  service_category: Identity and Access Management
  slug: corbado-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/corbado.png
json_schemas:
- name: ConnectTokenCreateReq
  property_count: 3
  slug: corbado-connect-token-create-req
- name: ConnectTokenList
  property_count: 2
  slug: corbado-connect-token-list
- name: ConnectToken
  property_count: 6
  slug: corbado-connect-token
- name: ConnectTokenUpdateReq
  property_count: 1
  slug: corbado-connect-token-update-req
- name: CredentialList
  property_count: 1
  slug: corbado-credential-list
- name: ExportDownloadLink
  property_count: 2
  slug: corbado-export-download-link
- name: ExportList
  property_count: 1
  slug: corbado-export-list
- name: GenericRsp
  property_count: 4
  slug: corbado-generic-rsp
- name: IdentifierCreateReq
  property_count: 3
  slug: corbado-identifier-create-req
- name: IdentifierList
  property_count: 2
  slug: corbado-identifier-list
- name: Identifier
  property_count: 6
  slug: corbado-identifier
- name: IdentifierUpdateReq
  property_count: 1
  slug: corbado-identifier-update-req
- name: PasskeyAppendStartReq
  property_count: 2
  slug: corbado-passkey-append-start-req
- name: PasskeyData
  property_count: 8
  slug: corbado-passkey-data
- name: PasskeyEventCreateReq
  property_count: 2
  slug: corbado-passkey-event-create-req
- name: PasskeyEventList
  property_count: 1
  slug: corbado-passkey-event-list
- name: PasskeyEvent
  property_count: 4
  slug: corbado-passkey-event
- name: PasskeyFinishReq
  property_count: 2
  slug: corbado-passkey-finish-req
- name: PasskeyLoginStartReq
  property_count: 2
  slug: corbado-passkey-login-start-req
- name: PasskeyStartRsp
  property_count: 1
  slug: corbado-passkey-start-rsp
- name: PasskeyVerifySignedDataReq
  property_count: 2
  slug: corbado-passkey-verify-signed-data-req
- name: SessionList
  property_count: 2
  slug: corbado-session-list
- name: UserCreateReq
  property_count: 3
  slug: corbado-user-create-req
- name: UserList
  property_count: 2
  slug: corbado-user-list
- name: User
  property_count: 6
  slug: corbado-user
- name: UserUpdateReq
  property_count: 2
  slug: corbado-user-update-req
jsonld:
- class_count: 33
  name: Corbado Context
  property_count: 53
  slug: corbado-context
layout: provider
modified: '2026-06-20'
name: Corbado
nav: Providers
network: true
overview: 'Corbado publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Exports API, Identifiers API, PasskeyEvents API, and 4 more. Tagged areas include Authentication, Passkeys, WebAuthn, Passwordless, and CIAM.


  The Corbado catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Corbado''s developer surface includes signup flow, pricing, getting-started guide, API reference, authentication, documentation, engineering blog, and 33 more developer resources.'
plans:
- name: Corbado Plans Pricing
  plan_count: 4
  slug: corbado-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: Corbado Rate Limits
  slug: corbado-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Corbado API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: corbado-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.02
  coverage:
    artifact_dirs: 35
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 71.7
    developer_ergonomics: 44.8
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/corbado/corbado-2026-06-20T175018.png
security:
- kind: authentication
  name: Corbado Authentication
  slug: corbado-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Corbado Domain Security
  slug: corbado-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Corbado Vulnerability Disclosure
  slug: corbado-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Corbado Trust Center
  slug: corbado-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 4
skills:
- name: corbado-manage-identifiers
  slug: corbado-manage-identifiers
  url: https://artifacts.apis.io/corbado/skills/corbado-manage-identifiers.md
- name: corbado-passkey-events-management
  slug: corbado-passkey-events-management
  url: https://artifacts.apis.io/corbado/skills/corbado-passkey-events-management.md
- name: corbado-sessions-revoke
  slug: corbado-sessions-revoke
  url: https://artifacts.apis.io/corbado/skills/corbado-sessions-revoke.md
- name: corbado-user-create-and-retrieve
  slug: corbado-user-create-and-retrieve
  url: https://artifacts.apis.io/corbado/skills/corbado-user-create-and-retrieve.md
slug: corbado
tags:
- Authentication
- Passkeys
- WebAuthn
- Passwordless
- CIAM
- Identity
website: https://www.corbado.com
---
