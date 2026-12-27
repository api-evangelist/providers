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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CMS Blue Button 2.0 Agentic Access
  operation_count: 8
  slug: cms-blue-button-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: Medicare coverage resources, one per coverage type.
  name: CMS Blue Button 2.0 Coverage API
  slug: cms-blue-button-coverage-api
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: Medicare Parts A, B, and D claims as CARIN Blue Button EOB profiles.
  name: CMS Blue Button 2.0 ExplanationOfBenefit API
  slug: cms-blue-button-explanationofbenefit-api
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: FHIR capability statement.
  name: CMS Blue Button 2.0 Metadata API
  slug: cms-blue-button-metadata-api
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: Beneficiary demographic and administrative data.
  name: CMS Blue Button 2.0 Patient API
  slug: cms-blue-button-patient-api
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: OpenID Connect userinfo for the authorizing beneficiary.
  name: CMS Blue Button 2.0 User Info API
  slug: cms-blue-button-user-info-api
artifact_total: 18
collections:
- collection_type: open
  name: CMS Blue Button 2.0 Coverage API
  slug: open-cms-blue-button-coverage-api
- collection_type: open
  name: CMS Blue Button 2.0 Coverage ExplanationOfBenefit API
  slug: open-cms-blue-button-explanationofbenefit-api
- collection_type: open
  name: CMS Blue Button 2.0 Coverage Metadata API
  slug: open-cms-blue-button-metadata-api
- collection_type: open
  name: CMS Blue Button 2.0 Coverage Patient API
  slug: open-cms-blue-button-patient-api
- collection_type: open
  name: CMS Blue Button 2.0 Coverage UserInfo API
  slug: open-cms-blue-button-userinfo-api
- collection_type: open
  name: CMS Blue Button 2.0 API
  slug: open-cms-blue-button
common:
- group: agent
  href: https://artifacts.apis.io/cms-blue-button/agentic-access/cms-blue-button-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cms-blue-button-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cms-blue-button/security/cms-blue-button-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cms-blue-button-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cms-blue-button/authentication/cms-blue-button-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cms-blue-button-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://bluebutton.cms.gov
- group: docs
  title: ''
  type: Documentation
  url: https://bluebutton.cms.gov/api-documentation/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CMSgov
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.bluebutton.cms.gov
- group: start
  title: ''
  type: GettingStarted
  url: https://bluebutton.cms.gov/production-access/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bluebutton.cms.gov/terms/
- group: commercial
  href: https://artifacts.apis.io/cms-blue-button/plans/cms-blue-button-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cms-blue-button-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cms-blue-button/rate-limits/cms-blue-button-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cms-blue-button-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cms-blue-button/finops/cms-blue-button-finops.yml
  title: ''
  type: FinOps
  url: finops/cms-blue-button-finops.yml
- group: commercial
  href: https://artifacts.apis.io/cms-blue-button/terms/cms-blue-button-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cms-blue-button-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cms-blue-button/eligibility/cms-blue-button-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cms-blue-button-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cms-blue-button/data-license/cms-blue-button-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cms-blue-button-data-license.yml
created: '2026-07-11'
description: Blue Button 2.0 is the Centers for Medicare & Medicaid Services (CMS) API that lets Medicare beneficiaries share their Parts A, B, and D claims data with applications they trust. It is a FHIR R4 API conforming to the CARIN Blue Button Implementation Guide (CARIN Consumer Directed Payer Data Exchange), serving ExplanationOfBenefit, Patient, and Coverage resources for 60+ million people with Medicare. Access is patient-facing - each beneficiary authorizes an app through an OAuth 2.0 authorization-code flow (with mandatory PKCE) on Medicare.gov, choosing whether to share demographic data. A self-serve sandbox with synthetic enrollee data is open to everyone; production credentials are free but require CMS approval of the application.
finops:
- has_sources: true
  method: generated
  name: CMS Blue Button 2.0 Finops
  primary_unit: ''
  service_category: Healthcare Data
  slug: cms-blue-button-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cms-blue-button.png
layout: provider
modified: '2026-07-11'
name: CMS Blue Button 2.0
nav: Providers
network: true
overview: 'CMS Blue Button 2.0 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Coverage API, ExplanationOfBenefit API, Metadata API, and 2 more. Tagged areas include Blue Button, CARIN, Medicare, FHIR, and Claims Data.


  The CMS Blue Button 2.0 catalog on APIs.io includes 1 Spectral governance ruleset.


  CMS Blue Button 2.0''s developer surface includes authentication, documentation, sandbox, getting-started guide, and 11 more developer resources.'
plans:
- name: CMS Blue Button 2.0 Plans Pricing
  plan_count: 2
  slug: cms-blue-button-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: CMS Blue Button 2.0 Rate Limits
  slug: cms-blue-button-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: CMS Blue Button 2.0 API Rules
  rule_count: 68
  severity_counts:
    error: 64
    hint: 0
    info: 3
    warn: 1
  slug: cms-blue-button-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 12.1
      score: 11.0
      weight: 0.15
    base: 36.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.71
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 54.1
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 36.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cms-blue-button/cms-blue-button-2026-07-25T205758.png
security:
- kind: authentication
  name: CMS Blue Button 2.0 Authentication
  slug: cms-blue-button-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: CMS Blue Button 2.0 Domain Security
  slug: cms-blue-button-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cms-blue-button
tags:
- Blue Button
- CARIN
- Medicare
- FHIR
- Claims Data
- Patient Access
- Healthcare
- Government
website: https://bluebutton.cms.gov
---
