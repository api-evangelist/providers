---
access_model:
  confidence: low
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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 31.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: LoginID Agentic Access
  operation_count: 24
  slug: loginid-agentic-access
  summary_line: 24 operations · 22 acting
api_count: 1
apis:
- baseURL: https://api.loginid.io/fido2/v2
  baseurl_source: declared
  description: FIDO2 authentication flow
  name: LoginID Auth API
  slug: loginid-auth-api
- baseURL: https://api.loginid.io/fido2/v2
  baseurl_source: declared
  description: Error reporting endpoint
  name: LoginID Client Events API
  slug: loginid-client-events-api
- baseURL: https://api.loginid.io/fido2/v2
  baseurl_source: declared
  description: Multi Factor authentication flow methods
  name: LoginID Mfa API
  slug: loginid-mfa-api
- baseURL: https://api.loginid.io/fido2/v2
  baseurl_source: declared
  description: FIDO2 pass-key management
  name: LoginID Passkeys API
  slug: loginid-passkeys-api
- baseURL: https://api.loginid.io/fido2/v2
  baseurl_source: declared
  description: FIDO2 registration flow
  name: LoginID Reg API
  slug: loginid-reg-api
- baseURL: https://api.loginid.io/fido2/v2
  baseurl_source: declared
  description: FIDO2 transaction confirmation flow. This service is deprecated in favor of tx payload in auth.
  name: LoginID Tx API
  slug: loginid-tx-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/loginid/agentic-access/loginid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loginid-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/loginid/rules/loginid-rules.yml
  title: ''
  type: Spectral
  url: rules/loginid-rules.yml
- group: design
  href: https://artifacts.apis.io/loginid/json-ld/loginid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loginid-context.jsonld
- group: design
  href: https://artifacts.apis.io/loginid/vocabulary/loginid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loginid-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/loginid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/loginid/data-model/loginid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loginid-data-model.yml
- group: build
  href: https://artifacts.apis.io/loginid/cli/loginid-cli.yml
  title: ''
  type: CLI
  url: cli/loginid-cli.yml
- group: auth
  href: https://artifacts.apis.io/loginid/authentication/loginid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loginid-authentication.yml
- group: design
  href: https://artifacts.apis.io/loginid/errors/loginid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loginid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loginid/conformance/loginid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loginid-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loginid/llms/loginid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loginid-llms.txt
- group: other
  href: https://artifacts.apis.io/loginid/hosts/loginid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loginid-hosts.yml
- group: other
  href: https://artifacts.apis.io/loginid/vendors/loginid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loginid-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://build.loginid.ai/playground
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/loginid1
- group: auth
  href: https://artifacts.apis.io/loginid/security/loginid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loginid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loginid.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://loginid.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://loginid.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://loginid.ai/beta
- group: company
  title: ''
  type: Blog
  url: https://loginid.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loginid.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loginid.ai/terms
created: '2026-12-06'
description: LoginID provides AI‑enabled authentication and identity services, offering OAuth‑style flows, passkey support, and wallet integration for platforms, merchants, and developers. Their platform includes a developer portal, API reference, best‑practice guides, pricing information, and extensive documentation covering agent authentication, authorization, verification, and payment. LoginID emphasizes security compliance with standards such as NIST AAL2, SOC 2, PSD2, and PCI, and offers resources like a blog, privacy policy, and terms of service.
image: https://cdn.ploy.ai/bc55f2c6-9210-4f89-825d-ca01c1f2d10e/user/d32a1dd5-loginid-share-image-1200x630.webp
json_schemas:
- name: Aaguid
  property_count: 4
  slug: loginid-aaguid
- name: AuthInitRequestBody
  property_count: 6
  slug: loginid-auth-init-request-body
- name: AuthInit
  property_count: 6
  slug: loginid-auth-init
- name: MfaNext
  property_count: 5
  slug: loginid-mfa-next
- name: Mfa
  property_count: 8
  slug: loginid-mfa
- name: RegInitRequestBody
  property_count: 6
  slug: loginid-reg-init-request-body
jsonld:
- class_count: 50
  name: Loginid Context
  property_count: 103
  slug: loginid-context
layout: provider
modified: '2026-12-06'
name: LoginID
nav: Providers
network: true
overview: 'LoginID publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Auth API, Client Events API, Mfa API, and 3 more. Tagged areas include Company, Authentication, Artificial Intelligence, Identity, and OAuth.


  The LoginID catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LoginID''s developer surface includes CLI, authentication, sandbox, documentation, API reference, getting-started guide, engineering blog, and 16 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: LoginID API Rules
  rule_count: 56
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 6
  slug: loginid-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.41
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 68.1
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/loginid/loginid-2026-12-08T225207.png
security:
- kind: authentication
  name: LoginID Authentication
  slug: loginid-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LoginID Domain Security
  slug: loginid-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: loginid-auth-webauthn-flow
  slug: loginid-auth-webauthn-flow
  url: https://artifacts.apis.io/loginid/skills/loginid-auth-webauthn-flow.md
- name: loginid-reg-registration
  slug: loginid-reg-registration
  url: https://artifacts.apis.io/loginid/skills/loginid-reg-registration.md
slug: loginid
tags:
- Company
- Authentication
- Artificial Intelligence
- Identity
- OAuth
- Security
website: https://loginid.ai/
---
