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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 95
  human_in_the_loop: 6
  name: SlashID Agentic Access
  operation_count: 156
  slug: slashid-agentic-access
  summary_line: 156 operations · 95 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.slashid.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Identity Management API from SlashID — 72 operation(s) for identity management.
  name: SlashID Identity Management API
  slug: slashid-identity-management-api
- baseURL: https://api.slashid.com
  baseurl_source: declared
  conformant_ops: 1
  description: The OIDC discovery API from SlashID — 2 operation(s) for oidc discovery.
  name: SlashID OIDC discovery API
  slug: slashid-oidc-discovery-api
- baseURL: https://api.slashid.com
  baseurl_source: declared
  description: The Organization SSO config API from SlashID — 4 operation(s) for organization sso config.
  name: SlashID Organization SSO config API
  slug: slashid-organization-sso-config-api
- baseURL: https://api.slashid.com
  baseurl_source: declared
  description: The Organization Webhooks API from SlashID — 5 operation(s) for organization webhooks.
  name: SlashID Organization Webhooks API
  slug: slashid-organization-webhooks-api
- baseURL: https://api.slashid.com
  baseurl_source: declared
  description: The Super Admin Management API from SlashID — 3 operation(s) for super admin management.
  name: SlashID Super Admin Management API
  slug: slashid-super-admin-management-api
- baseURL: https://api.slashid.com
  baseurl_source: declared
  description: The Tokens API from SlashID — 3 operation(s) for tokens.
  name: SlashID Tokens API
  slug: slashid-tokens-api
- baseURL: https://api.slashid.com
  baseurl_source: declared
  description: The Workflows API from SlashID — 10 operation(s) for workflows.
  name: SlashID Workflows API
  slug: slashid-workflows-api
artifact_total: 52
collections:
- collection_type: open
  name: SlashID Groups API
  slug: open-slashid-groups-api
- collection_type: open
  name: SlashID Groups Identity Management API
  slug: open-slashid-identity-management-api
- collection_type: open
  name: SlashID Groups OAuth2 API
  slug: open-slashid-oauth2-api
- collection_type: open
  name: SlashID Groups OIDC discovery API
  slug: open-slashid-oidc-discovery-api
- collection_type: open
  name: SlashID Groups Organization Allowed Domains API
  slug: open-slashid-organization-allowed-domains-api
- collection_type: open
  name: SlashID Groups Organization Attributes API
  slug: open-slashid-organization-attributes-api
- collection_type: open
  name: SlashID Groups Organization Email Templates API
  slug: open-slashid-organization-email-templates-api
- collection_type: open
  name: SlashID Groups Organization External Credentials API
  slug: open-slashid-organization-external-credentials-api
- collection_type: open
  name: SlashID Groups Organization KYC config API
  slug: open-slashid-organization-kyc-config-api
- collection_type: open
  name: SlashID Groups Organization SSO config API
  slug: open-slashid-organization-sso-config-api
- collection_type: open
  name: SlashID Groups Organization Token Template API
  slug: open-slashid-organization-token-template-api
- collection_type: open
  name: SlashID Groups Organization Webhooks API
  slug: open-slashid-organization-webhooks-api
- collection_type: open
  name: SlashID Groups Organizations API
  slug: open-slashid-organizations-api
- collection_type: open
  name: SlashID Groups Person Attributes API
  slug: open-slashid-person-attributes-api
- collection_type: open
  name: SlashID Groups Person Consents API
  slug: open-slashid-person-consents-api
- collection_type: open
  name: SlashID Groups Person Credentials API
  slug: open-slashid-person-credentials-api
- collection_type: open
  name: SlashID Groups Person handles API
  slug: open-slashid-person-handles-api
- collection_type: open
  name: SlashID Groups Persons API
  slug: open-slashid-persons-api
- collection_type: open
  name: SlashID Groups Persons Bulk Import API
  slug: open-slashid-persons-bulk-import-api
- collection_type: open
  name: SlashID Groups RBAC API
  slug: open-slashid-rbac-api
- collection_type: open
  name: SlashID Groups SSO API
  slug: open-slashid-sso-api
- collection_type: open
  name: SlashID Groups Super Admin Management API
  slug: open-slashid-super-admin-management-api
- collection_type: open
  name: SlashID Groups Tokens API
  slug: open-slashid-tokens-api
- collection_type: open
  name: SlashID Groups Workflows API
  slug: open-slashid-workflows-api
common:
- group: other
  href: https://artifacts.apis.io/slashid/capabilities/slashid-capability-edges.yml
  title: SlashID Business Capability Map
  type: CapabilityMap
  url: capabilities/slashid-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/slashid/agentic-access/slashid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slashid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/slashid/security/slashid-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/slashid-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/slashid/security/slashid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slashid-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/slashid/authentication/slashid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slashid-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.slashid.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.slashid.dev/docs/intro
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/slashid
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/slashid
- group: company
  title: ''
  type: Blog
  url: https://www.slashid.dev/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.slashid.dev/
- group: other
  title: ''
  type: X
  url: https://x.com/slashid_dev
- group: start
  title: ''
  type: Signup
  url: https://console.slashid.dev/signup
- group: commercial
  href: https://artifacts.apis.io/slashid/plans/slashid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slashid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/slashid/rate-limits/slashid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/slashid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/slashid/finops/slashid-finops.yml
  title: ''
  type: FinOps
  url: finops/slashid-finops.yml
- group: design
  href: https://artifacts.apis.io/slashid/vocabulary/slashid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slashid-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/slashid/json-ld/slashid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slashid-context.jsonld
- group: other
  href: https://artifacts.apis.io/slashid/compliance/slashid-compliance.yml
  title: ''
  type: Attestations
  url: compliance/slashid-compliance.yml
created: '2026-06-12'
description: 'SlashID is a developer-first identity platform that provides REST APIs for passwordless authentication, multi-factor authentication, passkeys, and comprehensive user management across web and mobile applications. The platform offers three core modules: Identity Management for building authentication and user lifecycle flows, Identity Protection for monitoring and remediating security events across human and non-human identities, and Gate for identity-based traffic authorization at the API and workload edge. SlashID supports multiple authentication factors including magic links, biometrics, TOTP, and SSO, with global availability and an event-driven architecture. The service publishes an OpenAPI 1.1 specification and offers JavaScript, React, and Remix SDKs alongside API-key and OAuth2/OIDC authentication.'
examples:
- key_count: 3
  name: SlashID Credential Example
  slug: slashid-credential-example
- key_count: 4
  name: SlashID Oauth2 Token Request Example
  slug: slashid-oauth2-token-request-example
- key_count: 6
  name: SlashID Person Example
  slug: slashid-person-example
- key_count: 5
  name: SlashID Webhook Example
  slug: slashid-webhook-example
- key_count: 4
  name: SlashID Workflow Example
  slug: slashid-workflow-example
finops:
- has_sources: false
  method: generated
  name: SlashID Finops
  primary_unit: ''
  service_category: ''
  slug: slashid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/slashid.png
json_schemas:
- name: Credential
  property_count: 0
  slug: credential
- name: OrganizationResponse
  property_count: 4
  slug: organization-response
- name: PersonHandle
  property_count: 2
  slug: person-handle
- name: PersonRet
  property_count: 7
  slug: person-ret
- name: PostOAuth2TokenRequest
  property_count: 0
  slug: post-o-auth2-token-request
- name: Webhook
  property_count: 1
  slug: webhook
- name: WorkflowWithConfiguration
  property_count: 0
  slug: workflow-with-configuration
jsonld:
- class_count: 0
  name: Slashid Context
  property_count: 46
  slug: slashid-context
layout: provider
modified: '2026-06-12'
name: SlashID
nav: Providers
network: true
overview: 'SlashID publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Identity Management API, OIDC discovery API, Organization SSO config API, and 4 more. Tagged areas include Identity, Authentication, Passwordless, MFA, and Passkeys.


  The SlashID catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SlashID''s developer surface includes authentication, documentation, engineering blog, signup flow, and 15 more developer resources.'
plans:
- name: SlashID Plans Pricing
  plan_count: 3
  slug: slashid-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: SlashID Rate Limits
  slug: slashid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SlashID — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: slashid-jsonschema-spectral-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 38.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.11
  coverage:
    artifact_dirs: 25
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 23.5
    contract_quality: 66.5
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/slashid/slashid-2026-06-20T194022.png
security:
- kind: authentication
  name: SlashID Authentication
  slug: slashid-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: SlashID Domain Security
  slug: slashid-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: SlashID Trust Center
  slug: slashid-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: slashid
tags:
- Identity
- Authentication
- Passwordless
- MFA
- Passkeys
- User Management
- CIAM
- OAuth
- OpenID Connect
- SSO
- RBAC
- Security
website: https://www.slashid.dev/
---
