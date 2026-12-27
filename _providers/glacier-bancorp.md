---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The OpenID Connect issuer Glacier Bank serves at connect.glacierbank.com for its Jack Henry Banno Digital Toolkit tenant. Issuer https://connect.glacierbank.com/a/consumer/api/v0/oidc; the base URL fo
  name: Glacier Bank Digital Banking OIDC (Banno tenant)
  slug: glacier-bancorp-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/glacier-bancorp/finops/glacier-bancorp-finops.yml
  title: ''
  type: FinOps
  url: finops/glacier-bancorp-finops.yml
- group: auth
  href: https://artifacts.apis.io/glacier-bancorp/security/glacier-bancorp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glacier-bancorp-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/glacier-bancorp-inc
- group: company
  title: ''
  type: Website
  url: https://www.glacierbancorp.com
- group: auth
  href: https://artifacts.apis.io/glacier-bancorp/authentication/glacier-bancorp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glacier-bancorp-authentication.yml
- group: auth
  href: https://artifacts.apis.io/glacier-bancorp/scopes/glacier-bancorp-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/glacier-bancorp-scopes.yml
- group: design
  href: https://artifacts.apis.io/glacier-bancorp/conformance/glacier-bancorp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glacier-bancorp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/glacier-bancorp/well-known/glacier-bancorp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glacier-bancorp-well-known.yml
- group: agent
  href: https://artifacts.apis.io/glacier-bancorp/llms/glacier-bancorp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glacier-bancorp-llms.txt
- group: commercial
  href: https://artifacts.apis.io/glacier-bancorp/plans/glacier-bancorp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glacier-bancorp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/glacier-bancorp/rate-limits/glacier-bancorp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/glacier-bancorp-rate-limits.yml
- group: start
  title: ''
  type: Login
  url: https://connect.glacierbank.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.glacierbank.com/personal/open-an-account
- group: operate
  title: ''
  type: Support
  url: https://www.glacierbank.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.glacierbank.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.glacierbank.com/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/glacier-bancorp/terms/glacier-bancorp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/glacier-bancorp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/glacier-bancorp/privacy/glacier-bancorp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/glacier-bancorp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/glacier-bancorp/eligibility/glacier-bancorp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/glacier-bancorp-eligibility.yml
created: '2026-04-19'
description: 'Glacier Bancorp, Inc. (NYSE: GBCI) is a Kalispell, Montana bank holding company operating Glacier Bank and its division banks across the western United States. It runs no developer program and publishes no OpenAPI: the only machine-readable API surface it serves from its own hosts is the OpenID Connect issuer for Glacier Bank''s Jack Henry Banno digital-banking tenant at connect.glacierbank.com, which advertises 116 OAuth scopes covering accounts, transfers, bill pay, ACH batches, wire transfers, positive pay and Zelle. Client credentials for that issuer are provisioned out of band, not self-service.'
finops:
- has_sources: true
  method: generated
  name: Glacier Bancorp Finops
  primary_unit: ''
  service_category: Banking
  slug: glacier-bancorp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/glacier-bancorp.png
layout: provider
modified: '2026-09-14'
name: Glacier Bancorp
nav: Providers
network: true
overview: 'Glacier Bancorp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Financial Services, Digital Banking, Authentication, and Treasury Management.


  Glacier Bancorp''s developer surface includes authentication, signup flow, support, and 16 more developer resources.'
plans:
- name: Glacier Bancorp Plans Pricing
  plan_count: 1
  slug: glacier-bancorp-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: Glacier Bancorp Rate Limits
  slug: glacier-bancorp-rate-limits
scopes:
- name: Glacier Bancorp Scopes
  scope_count: 116
  slug: glacier-bancorp-scopes
  summary_line: 116 scopes
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 20.4
      score: 28.1
      weight: 0.15
    base: 21.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.35
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 22.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glacier-bancorp/glacier-bancorp-2026-10-11T104926.png
security:
- kind: authentication
  name: Glacier Bancorp Authentication
  slug: glacier-bancorp-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Glacier Bancorp Domain Security
  slug: glacier-bancorp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: glacier-bancorp
tags:
- Banking
- Financial Services
- Digital Banking
- Authentication
- Treasury Management
website: https://www.glacierbancorp.com
---
