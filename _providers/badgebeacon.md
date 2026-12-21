---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 12
asyncapis:
- description: ''
  name: Badgebeacon Webhooks
  slug: badgebeacon-webhooks
common:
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
  url: https://badgebeacon.com/legal/privacy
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
  type: Hosts
  url: hosts/badgebeacon-hosts.yml
- group: other
  href: https://artifacts.apis.io/badgebeacon/vendors/badgebeacon-vendors.yml
  title: ''
  type: Vendors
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
  url: https://badgebeacon.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://badgebeacon.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://badgebeacon.com/legal/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.badgebeacon.com</span
- group: docs
  title: ''
  type: APIReference
  url: https://badgebeacon.com/docs/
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
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://badgebeacon.com/api/mcp
  - status: null
    url: https://api.badgebeacon.com/api/mcp
  - status: 200
    url: https://badgebeacon.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-07'
description: BadgeBeacon provides a platform for issuing and verifying digital credentials, including Open Badges and W3C Verifiable Credentials. Organizations can create, sign, and manage certificates using Ed25519 signatures, and recipients can present these credentials for verification. The service offers APIs for credential issuance, validation, revocation, and status checks, as well as a developer portal with documentation, SDKs, and tools for integration. BadgeBeacon supports free trials and paid plans, catering to both developers and enterprises seeking secure, standards‑based digital badge solutions.
image: https://badgebeacon.com/images/console-dashboard.webp
json_schemas:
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
jsonld:
- class_count: 13
  name: Badgebeacon Context
  property_count: 24
  slug: badgebeacon-context
layout: provider
modified: '2026-12-07'
name: BadgeBeacon
nav: Providers
network: true
overview: 'BadgeBeacon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Credentials, Verifiable Credentials, Open Badges, Ed25519, and API Platform.


  The BadgeBeacon catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BadgeBeacon''s developer surface includes support, API reference, documentation, pricing, and 18 more developer resources.'
plans:
- name: BadgeBeacon Plans Pricing
  plan_count: 6
  slug: badgebeacon-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: BadgeBeacon API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: badgebeacon-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 39.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.47
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.5
    catalog_earned_first_party: 12.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 38.0
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    score: 26.5
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BadgeBeacon Domain Security
  slug: badgebeacon-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BadgeBeacon Vulnerability Disclosure
  slug: badgebeacon-vulnerability-disclosure
  summary_line: security.txt · contact published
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
