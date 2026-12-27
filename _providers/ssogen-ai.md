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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Automation API provides programmatic access to SSOGEN services via a REST interface. Base address is the SSOGEN domain followed by /api (e.g., https://<your-ssogen-domain>/api).
  name: Automation API
  slug: automation-api
- description: SSOGEN Corporation API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: SSOGEN Corporation API
  slug: ssogen-ai-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/ssogen-ai/rules/ssogen-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ssogen-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ssogen-ai/json-ld/ssogen-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ssogen-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/ssogen-ai/vocabulary/ssogen-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ssogen-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ssogen-ai/data-model/ssogen-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ssogen-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ssogen-ai/authentication/ssogen-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ssogen-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/ssogen-ai/conformance/ssogen-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ssogen-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ssogen-ai/llms/ssogen-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ssogen-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/ssogen-ai/well-known/ssogen-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ssogen-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/ssogen-ai/well-known/ssogen-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ssogen-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ssogen-ai/hosts/ssogen-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ssogen-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ssogen-ai/vendors/ssogen-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ssogen-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ssogen.ai/terms/
- group: operate
  title: ''
  type: Support
  url: https://ssogen.ai/support/
- group: auth
  title: ''
  type: Security
  url: https://ssogen.ai/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ssogen.ai/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://ssogen.ai/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://ssogen.ai/docs/operations/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://ssogen.ai/learn/spring-boot-oauth2-oidc/
- group: auth
  href: https://artifacts.apis.io/ssogen-ai/security/ssogen-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ssogen-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ssogen-ai/security/ssogen-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ssogen-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ssogen-ai/security/ssogen-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ssogen-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ssogen.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://ssogen.ai/docs/operations/automation-api/
coverage:
  checked: '2026-12-20'
  detail: Documentation page https://ssogen.ai/docs/operations/automation-api/ provides API overview but no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://ssogen.ai/docs/operations/automation-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: SSOGEN Corporation provides enterprise identity and access management solutions, offering single sign‑on for AI agents, people, and applications. Their platform includes an identity provider, multi‑factor authentication, policy enforcement, and directory services, supporting integrations with ERP, Oracle, and other enterprise systems.
image: https://ssogen.ai/og/default.png
json_schemas:
- name: GetScimGroupsIdResponse
  property_count: 6
  slug: ssogen-ai-get-scim-groups-id-response
- name: PostScimUsersRequest
  property_count: 7
  slug: ssogen-ai-post-scim-users-request
- name: PostUsersRequest
  property_count: 7
  slug: ssogen-ai-post-users-request
- name: PutApiGatewayCertificatesCertificateidRequest
  property_count: 2
  slug: ssogen-ai-put-api-gateway-certificates-certificateid-request
- name: PutApiGatewayCertificatesCertificateidResponse
  property_count: 5
  slug: ssogen-ai-put-api-gateway-certificates-certificateid-response
- name: PutScimGroupsIdRequest
  property_count: 4
  slug: ssogen-ai-put-scim-groups-id-request
jsonld:
- class_count: 19
  name: Ssogen Ai Context
  property_count: 21
  slug: ssogen-ai-context
layout: provider
modified: '2026-12-20'
name: SSOGEN Corporation
nav: Providers
network: true
overview: 'SSOGEN Corporation is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Identity, Identity and Access Management, SSO, AI Agents, and Enterprise.


  The SSOGEN Corporation catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SSOGEN Corporation''s developer surface includes authentication, support, pricing, changelog, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: SSOGEN Corporation API Rules
  rule_count: 40
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 1
  slug: ssogen-ai-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 35.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.94
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 27.4
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SSOGEN Corporation Authentication
  slug: ssogen-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SSOGEN Corporation Domain Security
  slug: ssogen-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SSOGEN Corporation Vulnerability Disclosure
  slug: ssogen-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SSOGEN Corporation Trust Center
  slug: ssogen-ai-trust-center
  summary_line: trust center published
slug: ssogen-ai
tags:
- Identity
- Identity and Access Management
- SSO
- AI Agents
- Enterprise
website: https://ssogen.ai/
---
