---
access_model:
  confidence: medium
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
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 7
  name: BadgeBeacon Agentic Access
  operation_count: 103
  slug: badgebeacon-agentic-access
  summary_line: 103 operations · 58 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.badgebeacon.com/api
  baseurl_source: declared
  description: REST API for issuing, verifying, renewing, suspending and revoking Ed25519-signed digital certificates and Open Badges / W3C Verifiable Credentials, plus public verification, Open Badges validation, t
  name: BadgeBeacon Verifiable Credential API
  slug: badgebeacon-verifiable-credential-api
- description: Remote Model Context Protocol server that lets agents verify certificates and validate Open Badges anonymously, and list templates, list, issue and revoke certificates with an organization API key.
  name: BadgeBeacon MCP Server
  slug: badgebeacon-mcp-server
artifact_total: 22
asyncapis:
- description: ''
  name: Badgebeacon Webhooks
  slug: badgebeacon-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/badgebeacon/agentic-access/badgebeacon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/badgebeacon-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/badgebeacon/rate-limits/badgebeacon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/badgebeacon-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/badgebeacon/rules/badgebeacon-rules.yml
  title: ''
  type: Spectral
  url: rules/badgebeacon-rules.yml
- group: design
  href: https://artifacts.apis.io/badgebeacon/json-ld/badgebeacon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/badgebeacon-context.jsonld
- group: design
  href: https://artifacts.apis.io/badgebeacon/vocabulary/badgebeacon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/badgebeacon-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/badgebeacon/data-model/badgebeacon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/badgebeacon-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://badgebeacon.com/security
- group: design
  href: https://artifacts.apis.io/badgebeacon/errors/badgebeacon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/badgebeacon-problem-types.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://badgebeacon.com/status
- group: start
  title: ''
  type: Sandbox
  url: https://badgebeacon.com/console/
- group: start
  title: ''
  type: Login
  url: https://badgebeacon.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://badgebeacon.com/blog/tag/getting-started
- group: auth
  href: https://artifacts.apis.io/badgebeacon/authentication/badgebeacon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/badgebeacon-authentication.yml
- group: auth
  href: https://artifacts.apis.io/badgebeacon/security/badgebeacon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/badgebeacon-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/badgebeacon/plans/badgebeacon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/badgebeacon-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/badgebeacon/asyncapi/badgebeacon-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/badgebeacon-webhooks.yml
- group: auth
  title: ''
  type: Security
  url: https://badgebeacon.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/badgebeacon/conformance/badgebeacon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/badgebeacon-conformance.yml
- group: agent
  href: https://artifacts.apis.io/badgebeacon/llms/badgebeacon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/badgebeacon-llms.txt
- group: other
  href: https://artifacts.apis.io/badgebeacon/a2a/badgebeacon-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/badgebeacon-a2a.yml
- group: auth
  href: https://artifacts.apis.io/badgebeacon/well-known/badgebeacon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/badgebeacon-security.txt
- group: agent
  href: https://artifacts.apis.io/badgebeacon/well-known/badgebeacon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/badgebeacon-well-known.yml
- group: other
  href: https://artifacts.apis.io/badgebeacon/hosts/badgebeacon-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/badgebeacon-hosts.yml
- group: other
  href: https://artifacts.apis.io/badgebeacon/vendors/badgebeacon-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/badgebeacon-vendors.yml
- group: build
  href: https://artifacts.apis.io/badgebeacon/packages/badgebeacon-packages.yml
  title: ''
  type: SDKs
  url: packages/badgebeacon-packages.yml
- group: build
  href: https://artifacts.apis.io/badgebeacon/packages/badgebeacon-packages.yml
  title: ''
  type: Packages
  url: packages/badgebeacon-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://badgebeacon.com/terms
- group: operate
  title: ''
  type: Support
  url: https://badgebeacon.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://badgebeacon.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.badgebeacon.com
- group: docs
  title: ''
  type: APIReference
  url: https://badgebeacon.com/docs/api
- group: auth
  href: https://artifacts.apis.io/badgebeacon/security/badgebeacon-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/badgebeacon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/badgebeacon/security/badgebeacon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/badgebeacon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://badgebeacon.com
- group: docs
  title: ''
  type: Documentation
  url: https://badgebeacon.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://badgebeacon.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://badgebeacon.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://badgebeacon.com/changelog
created: '2026-12-07'
description: BadgeBeacon provides a platform for issuing and verifying digital credentials, including Open Badges and W3C Verifiable Credentials. Organizations can create, sign, and manage certificates using Ed25519 signatures, and recipients can present these credentials for verification. The service offers APIs for credential issuance, validation, revocation, and status checks, as well as a developer portal with documentation, SDKs, and tools for integration. BadgeBeacon supports free trials and paid plans, catering to both developers and enterprises seeking secure, standards‑based digital badge solutions.
image: https://badgebeacon.com/images/console-dashboard.webp
json_schemas:
- name: CredentialStatus
  property_count: 0
  slug: badgebeacon-credential-status
- name: GetApiCertificatesResponse
  property_count: 5
  slug: badgebeacon-get-api-certificates-response
- name: GetApiOpenapiJsonResponse
  property_count: 3
  slug: badgebeacon-get-api-openapi-json-response
- name: GetApiVerifyResponse
  property_count: 5
  slug: badgebeacon-get-api-verify-response
- name: PostApiCertificatesIssueRequest
  property_count: 4
  slug: badgebeacon-post-api-certificates-issue-request
- name: PostApiCertificatesIssueResponse
  property_count: 4
  slug: badgebeacon-post-api-certificates-issue-response
- name: PostApiVerifyRequest
  property_count: 2
  slug: badgebeacon-post-api-verify-request
- name: PublicJwk
  property_count: 7
  slug: badgebeacon-public-jwk
- name: VerifyCertificate
  property_count: 14
  slug: badgebeacon-verify-certificate
jsonld:
- class_count: 13
  name: Badgebeacon Context
  property_count: 24
  slug: badgebeacon-context
layout: provider
mcp_servers:
- description: Remote MCP server (badgebeacon-mcp 2.0.0) for verifying BadgeBeacon certificates, validating third-party Open Badges, and issuing, listing and revoking certificates with an organization API key.
  name: BadgeBeacon MCP Server
  slug: badgebeacon-mcp-server
modified: '2026-12-21'
name: BadgeBeacon
nav: Providers
network: true
overview: 'BadgeBeacon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Verifiable Credential API, and 1 more. Tagged areas include Digital Credentials, Verifiable Credentials, Open Badges, Ed25519, and API Platform.


  The BadgeBeacon catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BadgeBeacon''s developer surface includes sandbox, getting-started guide, authentication, support, API reference, documentation, pricing, and 31 more developer resources.'
plans:
- name: BadgeBeacon Plans Pricing
  plan_count: 6
  slug: badgebeacon-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: BadgeBeacon Rate Limits
  slug: badgebeacon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: BadgeBeacon API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 3
  slug: badgebeacon-rules
score:
  band: strong
  composite: 64.2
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
    base: 61.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.18
  coverage:
    artifact_dirs: 24
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 22.7
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 52.8
    developer_ergonomics: 69.8
    discoverability: 85.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BadgeBeacon Authentication
  slug: badgebeacon-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: BadgeBeacon Domain Security
  slug: badgebeacon-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BadgeBeacon Vulnerability Disclosure
  slug: badgebeacon-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: BadgeBeacon Trust Center
  slug: badgebeacon-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: badgebeacon
tags:
- Digital Credentials
- Verifiable Credentials
- Open Badges
- Ed25519
- API Platform
- Software-as-a-Service
website: https://badgebeacon.com
---
