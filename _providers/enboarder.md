---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    error_semantics: documented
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for launching basic and advanced Enboarder workflows, updating and cancelling running workflows, managing employee profiles and photos, and exporting workflow and form reporting data. Paths a
  name: Enboarder REST API
  slug: enboarder-rest-api
- description: SCIM 2.0 user provisioning and management API for creating, reading, updating and deactivating Enboarder users from an identity provider. Exposes the standard discovery endpoints (/scim/v2/ServiceProv
  name: Enboarder SCIM 2.0 API
  slug: enboarder-scim-api
artifact_total: 11
asyncapis:
- description: ''
  name: Enboarder Webhooks
  slug: enboarder-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/enboarder/security/enboarder-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/enboarder-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://enboarder.com/legal/vulnerability/
- group: auth
  href: https://artifacts.apis.io/enboarder/security/enboarder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enboarder-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/enboarder/security/enboarder-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/enboarder-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://enboarder.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.enboarder.com/en/collections/2404029-enboarder-api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://help.enboarder.com/en/collections/1706630-integration-information
- group: docs
  title: ''
  type: APIReference
  url: https://help.enboarder.com/en/collections/2404029-enboarder-api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://help.enboarder.com/en/articles/4151199-enboarder-api-docs-authentication-overview
- group: operate
  title: ''
  type: Support
  url: https://help.enboarder.com/en/
- group: company
  title: ''
  type: Blog
  url: https://enboarder.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/enboarder
- group: commercial
  title: ''
  type: Pricing
  url: https://enboarder.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enboarder.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enboarder.com/legal/privacy/
- group: auth
  title: ''
  type: Trust
  url: https://enboarder.com/trust/
- group: auth
  title: ''
  type: Compliance
  url: https://enboarder.com/legal/security/
- group: agent
  href: https://artifacts.apis.io/enboarder/llms/enboarder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enboarder-llms.txt
- group: auth
  href: https://artifacts.apis.io/enboarder/authentication/enboarder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enboarder-authentication.yml
- group: auth
  href: https://artifacts.apis.io/enboarder/scopes/enboarder-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/enboarder-scopes.yml
- group: design
  href: https://artifacts.apis.io/enboarder/conventions/enboarder-conventions.yml
  title: ''
  type: Conventions
  url: conventions/enboarder-conventions.yml
- group: design
  href: https://artifacts.apis.io/enboarder/errors/enboarder-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/enboarder-error-codes.yml
- group: design
  href: https://artifacts.apis.io/enboarder/lifecycle/enboarder-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/enboarder-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/enboarder/conformance/enboarder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enboarder-conformance.yml
- group: design
  href: https://artifacts.apis.io/enboarder/data-model/enboarder-data-model.yml
  title: ''
  type: DataModel
  url: data-model/enboarder-data-model.yml
- group: design
  href: https://artifacts.apis.io/enboarder/asyncapi/enboarder-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/enboarder-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/enboarder/rate-limits/enboarder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/enboarder-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/enboarder/plans/enboarder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enboarder-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/enboarder/terms/enboarder-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enboarder-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enboarder/privacy/enboarder-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enboarder-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enboarder/compliance/enboarder-compliance.yml
  title: ''
  type: Attestations
  url: compliance/enboarder-compliance.yml
- group: other
  href: https://artifacts.apis.io/enboarder/eligibility/enboarder-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enboarder-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/enboarder/ai-preferences/enboarder-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/enboarder-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/enboarder/data-license/enboarder-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/enboarder-data-license.yml
created: '2026-08-12'
description: Enboarder is an employee onboarding and people-activation platform used by HR teams, managers and IT to design, automate and measure personalized employee journeys across preboarding, onboarding, compliance, internal transitions, offboarding and enablement. It exposes a regional REST API for launching, updating, cancelling and reporting on workflows, managing employee profiles and exporting form data, a SCIM 2.0 endpoint for user provisioning, and an outbound Webhook module that posts configurable JSON payloads to downstream systems such as Slack, Jira and ServiceNow. API access is region-scoped across Australia, the EU, the United States and Canada, and is authenticated with either an account API key or OAuth 2.0 client credentials.
finops:
- has_sources: true
  method: derived
  name: Enboarder Finops
  primary_unit: ''
  service_category: ''
  slug: enboarder-finops
  template: true
image: https://enboarder.com/wp-content/uploads/og-home.jpg
layout: provider
modified: '2026-08-12'
name: Enboarder
nav: Providers
network: true
overview: 'Enboarder is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Employee Onboarding, Employee Experience, and HR Technology.


  The Enboarder catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Enboarder''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 27 more developer resources.'
plans:
- name: Enboarder Plans Pricing
  plan_count: 5
  slug: enboarder-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Enboarder Rate Limits
  slug: enboarder-rate-limits
scopes:
- name: Enboarder Scopes
  scope_count: 3
  slug: enboarder-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.06
      facet: regulatory
      mean: 18.8
      score: 45.9
      weight: 0.15
    base: 48.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.16
  coverage:
    artifact_dirs: 29
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 52.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enboarder/enboarder-2026-08-17T080919.png
security:
- kind: authentication
  name: Enboarder Authentication
  slug: enboarder-authentication
  summary_line: apiKey/oauth2/http · 4 schemes
- kind: domain-security
  name: Enboarder Domain Security
  slug: enboarder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Enboarder Vulnerability Disclosure
  slug: enboarder-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Enboarder Trust Center
  slug: enboarder-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001:2022, GDPR, CCPA
slug: enboarder
tags:
- Company
- Human Resources
- Employee Onboarding
- Employee Experience
- HR Technology
- Workflow Automation
- SCIM
- Identity Provisioning
- Webhook
- Offboarding
website: https://enboarder.com/
---
