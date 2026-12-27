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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 0
  name: Hanko Agentic Access
  operation_count: 82
  slug: hanko-agentic-access
  summary_line: 82 operations · 51 acting
api_count: 3
apis:
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The Audit Logs API from Hanko — 2 operation(s) for audit logs.
  name: Hanko Audit Logs API
  slug: hanko-audit-logs-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The Credentials API from Hanko — 9 operation(s) for credentials.
  name: Hanko Credentials API
  slug: hanko-credentials-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The Email Management API from Hanko — 3 operation(s) for email management.
  name: Hanko Email Management API
  slug: hanko-email-management-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The Login API from Hanko — 2 operation(s) for login.
  name: Hanko Login API
  slug: hanko-login-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The Metrics API from Hanko — 1 operation(s) for metrics.
  name: Hanko Metrics API
  slug: hanko-metrics-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: Represents all objects which are related to MFA in common
  name: Hanko Mfa API
  slug: hanko-mfa-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The Passcode API from Hanko — 2 operation(s) for passcode.
  name: Hanko Passcode API
  slug: hanko-passcode-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The Password API from Hanko — 2 operation(s) for password.
  name: Hanko Password API
  slug: hanko-password-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The SAML API from Hanko — 3 operation(s) for saml.
  name: Hanko SAML API
  slug: hanko-saml-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The Session Management API from Hanko — 1 operation(s) for session management.
  name: Hanko Session Management API
  slug: hanko-session-management-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The Sessions API from Hanko — 1 operation(s) for sessions.
  name: Hanko Sessions API
  slug: hanko-sessions-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The Status API from Hanko — 1 operation(s) for status.
  name: Hanko Status API
  slug: hanko-status-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The Third Party API from Hanko — 2 operation(s) for third party.
  name: Hanko Third Party API
  slug: hanko-third-party-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The Token API from Hanko — 1 operation(s) for token.
  name: Hanko Token API
  slug: hanko-token-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The Transaction API from Hanko — 2 operation(s) for transaction.
  name: Hanko Transaction API
  slug: hanko-transaction-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The User Management API from Hanko — 5 operation(s) for user management.
  name: Hanko User Management API
  slug: hanko-user-management-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The User Metadata Management API from Hanko — 1 operation(s) for user metadata management.
  name: Hanko User Metadata Management API
  slug: hanko-user-metadata-management-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The Users API from Hanko — 9 operation(s) for users.
  name: Hanko Users API
  slug: hanko-users-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: Represents all objects which are related to WebAuthn in common
  name: Hanko Webauthn API
  slug: hanko-webauthn-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The Webhooks API from Hanko — 2 operation(s) for webhooks.
  name: Hanko Webhooks API
  slug: hanko-webhooks-api
- baseURL: https://{tenant_id}.hanko.io
  baseurl_source: declared
  description: The .well-known API from Hanko — 2 operation(s) for .well-known.
  name: Hanko .well-known API
  slug: hanko-well-known-api
artifact_total: 57
collections:
- collection_type: open
  name: Hanko Admin Audit Logs API
  slug: open-hanko-audit-logs-api
- collection_type: open
  name: Hanko Admin Audit Logs Credentials API
  slug: open-hanko-credentials-api
- collection_type: open
  name: Hanko Admin Audit Logs Email Management API
  slug: open-hanko-email-management-api
- collection_type: open
  name: Hanko Admin Audit Logs flow API
  slug: open-hanko-flow-api
- collection_type: open
  name: Hanko Admin Audit Logs Login API
  slug: open-hanko-login-api
- collection_type: open
  name: Hanko Admin Audit Logs Metrics API
  slug: open-hanko-metrics-api
- collection_type: open
  name: Hanko Admin Audit Logs mfa API
  slug: open-hanko-mfa-api
- collection_type: open
  name: Hanko Admin Audit Logs Passcode API
  slug: open-hanko-passcode-api
- collection_type: open
  name: Hanko Admin Audit Logs Password API
  slug: open-hanko-password-api
- collection_type: open
  name: Hanko Admin Audit Logs SAML API
  slug: open-hanko-saml-api
- collection_type: open
  name: Hanko Admin Audit Logs Session Management API
  slug: open-hanko-session-management-api
- collection_type: open
  name: Hanko Admin Audit Logs Sessions API
  slug: open-hanko-sessions-api
- collection_type: open
  name: Hanko Admin Audit Logs Status API
  slug: open-hanko-status-api
- collection_type: open
  name: Hanko Admin Audit Logs Third Party API
  slug: open-hanko-third-party-api
- collection_type: open
  name: Hanko Admin Audit Logs Token API
  slug: open-hanko-token-api
- collection_type: open
  name: Hanko Admin Audit Logs Transaction API
  slug: open-hanko-transaction-api
- collection_type: open
  name: Hanko Admin Audit Logs User Management API
  slug: open-hanko-user-management-api
- collection_type: open
  name: Hanko Admin Audit Logs User Metadata Management API
  slug: open-hanko-user-metadata-management-api
- collection_type: open
  name: Hanko Admin Audit Logs Users API
  slug: open-hanko-users-api
- collection_type: open
  name: Hanko Admin Audit Logs webauthn API
  slug: open-hanko-webauthn-api
- collection_type: open
  name: Hanko Admin Audit Logs Webhooks API
  slug: open-hanko-webhooks-api
- collection_type: open
  name: Hanko Admin Audit Logs .well-known API
  slug: open-hanko-well-known-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/hanko/overview
- group: other
  href: https://artifacts.apis.io/hanko/capabilities/hanko-capability-edges.yml
  title: Hanko Business Capability Map
  type: CapabilityMap
  url: capabilities/hanko-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hanko/agentic-access/hanko-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hanko-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hanko/security/hanko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hanko-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hanko/authentication/hanko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hanko-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.hanko.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hanko.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teamhanko
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/teamhanko
- group: company
  title: ''
  type: Blog
  url: https://www.hanko.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hanko.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hanko.io
- group: other
  title: ''
  type: X
  url: https://twitter.com/hanko
- group: commercial
  href: https://artifacts.apis.io/hanko/plans/hanko-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hanko-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hanko/rate-limits/hanko-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hanko-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hanko/finops/hanko-finops.yml
  title: ''
  type: FinOps
  url: finops/hanko-finops.yml
- group: design
  href: https://artifacts.apis.io/hanko/vocabulary/hanko-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hanko-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hanko/json-ld/hanko-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/hanko-context.jsonld
created: '2026-06-12'
description: Hanko is a passkey-first, open-source authentication platform that serves as a modern alternative to Auth0, Clerk, and WorkOS. It provides a REST API covering passkeys (WebAuthn/FIDO2), passwords, OAuth social login, SAML SSO, multi-factor authentication, and session management. Hanko is available as a managed cloud service and as a self-hosted open-source deployment, targeting developers who want to add passwordless authentication to their applications. The platform is headquartered in Germany and emphasizes privacy-first, European-hosted infrastructure with a free tier supporting up to 10,000 monthly active users.
examples:
- key_count: 3
  name: Hanko Passkey Registration Example
  slug: hanko-passkey-registration-example
- key_count: 3
  name: Hanko User Get Example
  slug: hanko-user-get-example
- key_count: 3
  name: Hanko Webauthn Login Initialize Example
  slug: hanko-webauthn-login-initialize-example
finops:
- has_sources: true
  method: generated
  name: Hanko Finops
  primary_unit: ''
  service_category: Security
  slug: hanko-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hanko.png
json_schemas:
- name: Hanko Session
  property_count: 8
  slug: hanko-session
- name: Hanko User
  property_count: 7
  slug: hanko-user
- name: Hanko WebAuthn Credential
  property_count: 11
  slug: hanko-webauthn-credential
jsonld:
- class_count: 6
  name: Hanko Context
  property_count: 30
  slug: hanko-context
layout: provider
modified: '2026-09-16'
name: Hanko
nav: Providers
network: true
overview: 'Hanko publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Audit Logs API, Credentials API, Email Management API, and 18 more. Tagged areas include Authentication, Passkeys, WebAuthn, FIDO2, and Identity.


  The Hanko catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hanko''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Hanko Plans Pricing
  plan_count: 4
  slug: hanko-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Hanko Rate Limits
  slug: hanko-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Hanko — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: hanko-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.87
  coverage:
    artifact_dirs: 19
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 67.0
    developer_ergonomics: 24.4
    discoverability: 71.4
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 36.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hanko/hanko-2026-06-20T182504.png
security:
- kind: authentication
  name: Hanko Authentication
  slug: hanko-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Hanko Domain Security
  slug: hanko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hanko
tags:
- Authentication
- Passkeys
- WebAuthn
- FIDO2
- Identity
- OAuth
- SAML
- Passwordless
- Open Source
- Identity Federation
website: https://www.hanko.io
---
