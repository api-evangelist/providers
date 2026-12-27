---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 1
  name: Google Identity Platform Agentic Access
  operation_count: 50
  slug: google-identity-platform-agentic-access
  summary_line: 50 operations · 31 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: The Tenant Management API enables developers to create and manage tenants for multi-tenant Identity Platform configurations. Each tenant can have its own set of identity providers, authentication sett
  name: Identity Platform Tenant Management API
  slug: identity-platform-tenant-management-api
- description: The OAuth Configuration API allows developers to programmatically manage OAuth identity provider configurations for Identity Platform projects. It supports configuring Google, Facebook, Apple, Microso
  name: Identity Platform OAuth Configuration API
  slug: identity-platform-oauth-configuration-api
- baseURL: https://identitytoolkit.googleapis.com
  baseurl_source: declared
  description: User account operations
  name: Google Identity Platform Accounts API
  phrasing_intents:
  - id: identitytoolkit.accounts.revokeToken
    intent: Revoke a user's identity provider token
    question: How do I revoke a user's Apple ID token from Identity Platform?
  - id: identitytoolkit.accounts.mfaEnrollment.withdraw
    intent: Remove a second factor from an account
    question: How do I remove one enrolled second factor from a user's account?
  - id: identitytoolkit.accounts.mfaEnrollment.finalize
    intent: Complete a second factor enrollment
    question: How do I finish enrolling a TOTP or phone second factor?
  - id: identitytoolkit.accounts.mfaEnrollment.start
    intent: Start enrolling a second factor
    question: How do I start enrolling a phone or TOTP second factor?
  - id: identitytoolkit.accounts.mfaSignIn.finalize
    intent: Verify an MFA challenge and sign in
    question: How do I verify a TOTP or phone code and complete multi-factor sign-in?
  - id: identitytoolkit.accounts.mfaSignIn.start
    intent: Send an MFA challenge
    question: How do I send a second factor challenge to a user?
  phrasing_ops: 6
  slug: google-identity-platform-accounts-api
- baseURL: https://identitytoolkit.googleapis.com
  baseurl_source: declared
  description: The Identity Platform Projects API from Google Identity Platform — 19 operation(s) for identity platform projects.
  name: Google Identity Platform Identity Platform Projects API
  phrasing_intents:
  - id: identitytoolkit.projects.updateConfig
    intent: Update the Identity Toolkit project config
    question: How do I change the reCAPTCHA settings for my Identity Toolkit project?
  - id: identitytoolkit.projects.getConfig
    intent: Get the Identity Toolkit config for a project
    question: What are the current Identity Toolkit settings for my Firebase project?
  - id: identitytoolkit.projects.identityPlatform.initializeAuth
    intent: Initialize Identity Platform for a project
    question: How do I turn on Identity Platform for a new Firebase project?
  - id: identitytoolkit.projects.defaultSupportedIdpConfigs.delete
    intent: Delete a default provider config
    question: How do I remove a default provider config from my project?
  - id: identitytoolkit.projects.defaultSupportedIdpConfigs.patch
    intent: Update a default provider config
    question: How do I disable a default provider config without deleting it?
  - id: identitytoolkit.projects.defaultSupportedIdpConfigs.get
    intent: Get a default provider config
    question: What are the settings of a default provider config in my project?
  - id: identitytoolkit.projects.defaultSupportedIdpConfigs.list
    intent: List default provider configs
    question: Which default identity providers are supported in my project?
  - id: identitytoolkit.projects.defaultSupportedIdpConfigs.create
    intent: Create a default provider config
    question: How do I add a default provider config to my project?
  phrasing_ops: 41
  slug: google-identity-platform-projects-api
- baseURL: https://identitytoolkit.googleapis.com
  baseurl_source: declared
  description: The DefaultSupportedIdps API from Google Identity Platform — 1 operation(s) for defaultsupportedidps.
  name: Google Identity Platform Default Supported Idps API
  phrasing_intents:
  - id: identitytoolkit.defaultSupportedIdps.list
    intent: List default identity providers
    question: Which identity providers are supported by default?
  phrasing_ops: 1
  slug: google-identity-platform-defaultsupportedidps-api
- baseURL: https://identitytoolkit.googleapis.com
  baseurl_source: declared
  description: The RecaptchaConfig API from Google Identity Platform — 1 operation(s) for recaptchaconfig.
  name: Google Identity Platform Recaptcha Config API
  phrasing_intents:
  - id: identitytoolkit.getRecaptchaConfig
    intent: Get reCAPTCHA Enterprise config
    question: What site key does reCAPTCHA Enterprise use for my client?
  phrasing_ops: 1
  slug: google-identity-platform-recaptchaconfig-api
- baseURL: https://identitytoolkit.googleapis.com
  baseurl_source: declared
  description: The Password Policy API from Google Identity Platform — 1 operation(s) for password policy.
  name: Google Identity Platform Password Policy API
  phrasing_intents:
  - id: identitytoolkit.getPasswordPolicy
    intent: Get the password policy
    question: What password policy is set on my project?
  phrasing_ops: 1
  slug: google-identity-platform-password-policy-api
- baseURL: https://openidconnect.googleapis.com
  baseurl_source: declared
  description: The OpenID Connect API from Google Identity Platform, for openid connect.
  name: Google Identity Platform OpenID Connect API
  slug: google-identity-platform-openid-connect-api
artifact_total: 33
collections:
- collection_type: open
  name: Google Identity Platform Google Identity Toolkit Accounts API
  slug: open-google-identity-platform-accounts-api
- collection_type: open
  name: Google Identity Platform Google Identity Toolkit API
  slug: open-identity-toolkit
common:
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S322151389:1794455802967090
- group: design
  href: https://artifacts.apis.io/google-identity-platform/rules/google-identity-platform-rules.yml
  title: ''
  type: Spectral
  url: rules/google-identity-platform-rules.yml
- group: design
  href: https://artifacts.apis.io/google-identity-platform/rules/google-identity-platform-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-identity-platform-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-identity-platform/vocabulary/google-identity-platform-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-identity-platform-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-identity-platform/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-identity-platform/data-model/google-identity-platform-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-identity-platform-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-identity-platform/changelog/google-identity-platform-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-identity-platform-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-identity-platform/conventions/google-identity-platform-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-identity-platform-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-identity-platform/lifecycle/google-identity-platform-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-identity-platform-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-identity-platform/errors/google-identity-platform-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-identity-platform-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-identity-platform/conformance/google-identity-platform-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-identity-platform-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-identity-platform/llms/google-identity-platform-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-identity-platform-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-identity-platform/well-known/google-identity-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-identity-platform-security.txt
- group: agent
  href: https://artifacts.apis.io/google-identity-platform/well-known/google-identity-platform-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-identity-platform-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-identity-platform/hosts/google-identity-platform-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-identity-platform-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-identity-platform/packages/google-identity-platform-packages.yml
  title: ''
  type: SDKs
  url: packages/google-identity-platform-packages.yml
- group: build
  href: https://artifacts.apis.io/google-identity-platform/packages/google-identity-platform-packages.yml
  title: ''
  type: Packages
  url: packages/google-identity-platform-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy?hl=en&fg=1
- group: auth
  href: https://artifacts.apis.io/google-identity-platform/scopes/google-identity-platform-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-identity-platform-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-identity-platform/overview
- group: commercial
  href: https://artifacts.apis.io/google-identity-platform/plans/google-identity-platform-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-identity-platform-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-identity-platform/rate-limits/google-identity-platform-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-identity-platform-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-identity-platform/finops/google-identity-platform-finops.yml
  title: ''
  type: FinOps
  url: finops/google-identity-platform-finops.yml
- group: other
  href: https://artifacts.apis.io/google-identity-platform/capabilities/google-identity-platform-capability-edges.yml
  title: Google Identity Platform Business Capability Map
  type: CapabilityMap
  url: capabilities/google-identity-platform-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: agent
  href: https://artifacts.apis.io/google-identity-platform/agentic-access/google-identity-platform-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-identity-platform-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-identity-platform/security/google-identity-platform-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-identity-platform-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-identity-platform/security/google-identity-platform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-identity-platform-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-identity-platform/authentication/google-identity-platform-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-identity-platform-authentication.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/identity-platform/pricing
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/identity-platform/docs/concepts
- group: start
  title: ''
  type: Console
  url: https://console.cloud.google.com/customer-identity
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/identity-platform/docs/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/identity-platform/docs/quickstart-email-password
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.google.com/identity-platform/docs/reference/rest
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/identity-platform/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloud.google.com/identity-platform/docs/release-notes
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/
- group: design
  href: https://artifacts.apis.io/google-identity-platform/json-ld/google-identity-platform-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-identity-platform-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
created: '2026-03-13'
description: Google Identity Platform provides authentication and identity management APIs that enable developers to add sign-in, user management, and multi-tenancy capabilities to applications using industry-standard protocols including OAuth 2.0, OpenID Connect, and SAML.
finops:
- has_sources: true
  method: generated
  name: Google Identity Platform Finops
  primary_unit: ''
  service_category: Identity
  slug: google-identity-platform-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-identity-platform.png
json_schemas:
- name: GoogleCloudIdentitytoolkitAdminV2Config
  property_count: 18
  slug: google-identity-platform-google-cloud-identitytoolkit-admin-v2-config
- name: GoogleCloudIdentitytoolkitAdminV2DefaultSupportedIdpConfig
  property_count: 5
  slug: google-identity-platform-google-cloud-identitytoolkit-admin-v2-default-supported-idp-config
- name: GoogleCloudIdentitytoolkitAdminV2InboundSamlConfig
  property_count: 5
  slug: google-identity-platform-google-cloud-identitytoolkit-admin-v2-inbound-saml-config
- name: GoogleCloudIdentitytoolkitAdminV2ListDefaultSupportedIdpsResponse
  property_count: 2
  slug: google-identity-platform-google-cloud-identitytoolkit-admin-v2-list-default-supported-idps-response
- name: GoogleCloudIdentitytoolkitAdminV2OAuthIdpConfig
  property_count: 7
  slug: google-identity-platform-google-cloud-identitytoolkit-admin-v2-oauth-idp-config
- name: GoogleCloudIdentitytoolkitAdminV2Tenant
  property_count: 18
  slug: google-identity-platform-google-cloud-identitytoolkit-admin-v2-tenant
- name: GoogleCloudIdentitytoolkitV2PasswordPolicy
  property_count: 5
  slug: google-identity-platform-google-cloud-identitytoolkit-v2-password-policy
- name: GoogleCloudIdentitytoolkitV2RecaptchaConfig
  property_count: 4
  slug: google-identity-platform-google-cloud-identitytoolkit-v2-recaptcha-config
- name: GoogleIamV1Policy
  property_count: 4
  slug: google-identity-platform-google-iam-v1-policy
- name: Google Identity Platform User Record
  property_count: 13
  slug: google-identity-platform-user
jsonld:
- class_count: 0
  name: Google Identity Platform Context
  property_count: 3
  slug: google-identity-platform-context
layout: provider
modified: '2026-11-11'
name: Google Identity Platform
nav: Providers
network: true
overview: 'Google Identity Platform publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Identity Platform Projects API, Default Supported Idps API, and 5 more. Tagged areas include Authentication, Google Cloud, Identity, Multi-Tenancy, and OpenID Connect.


  The Google Identity Platform catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Identity Platform''s developer surface includes changelog, authentication, pricing, developer console, support, getting-started guide, API reference, and 35 more developer resources.'
plans:
- name: Google Identity Platform Plans Pricing
  plan_count: 7
  slug: google-identity-platform-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 24
  name: Google Identity Platform Rate Limits
  slug: google-identity-platform-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Identity Platform — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-identity-platform-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Identity Platform API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 5
  slug: google-identity-platform-rules
scopes:
- name: Google Identity Platform Scopes
  scope_count: 2
  slug: google-identity-platform-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 60.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.38
  coverage:
    artifact_dirs: 35
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 63.4
    discoverability: 83.9
    operational_transparency: 66.7
  previous_composite: 64.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 83.3
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/google-identity-platform/google-identity-platform-2026-06-20T182213.png
security:
- kind: authentication
  name: Google Identity Platform Authentication
  slug: google-identity-platform-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Identity Platform Domain Security
  slug: google-identity-platform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Identity Platform Vulnerability Disclosure
  slug: google-identity-platform-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: configure-federation
  slug: google-identity-platform-configure-federation
  url: https://artifacts.apis.io/google-identity-platform/skills/google-identity-platform-configure-federation.md
- name: manage-tenants
  slug: google-identity-platform-manage-tenants
  url: https://artifacts.apis.io/google-identity-platform/skills/google-identity-platform-manage-tenants.md
slug: google-identity-platform
tags:
- Authentication
- Google Cloud
- Identity
- Multi-Tenancy
- OpenID Connect
- SAML
- Identity Federation
website: https://www.google.com/
---
