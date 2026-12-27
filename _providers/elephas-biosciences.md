---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The private backend API behind the Elephas Portal, the secure cloud-based web application through which clinicians, laboratories and research partners receive elive test reports and manage specimen re
  name: Elephas Portal API
  slug: elephas-biosciences-portal-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://elephas.com/
- group: start
  title: ''
  type: Login
  url: https://portal.elephas.com/
- group: operate
  title: ''
  type: Support
  url: https://elephas.com/get-in-touch
- group: company
  title: ''
  type: Blog
  url: https://elephas.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://elephas.com/news/rss.xml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://elephas.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elephas.com/privacy-policy
- group: operate
  title: ''
  type: FAQ
  url: https://elephas.com/faqs
- group: other
  title: ''
  type: Documents
  url: https://elephas.com/resources/documents
- group: other
  title: ''
  type: Publications
  url: https://elephas.com/resources/publications
- group: company
  title: ''
  type: Careers
  url: https://elephas.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elephasbiosciences
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/elephas-biosciences
- group: agent
  href: https://artifacts.apis.io/elephas-biosciences/well-known/elephas-biosciences-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elephas-biosciences-well-known.yml
- group: auth
  href: https://artifacts.apis.io/elephas-biosciences/authentication/elephas-biosciences-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elephas-biosciences-authentication.yml
- group: auth
  href: https://artifacts.apis.io/elephas-biosciences/scopes/elephas-biosciences-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/elephas-biosciences-scopes.yml
- group: auth
  href: https://artifacts.apis.io/elephas-biosciences/security/elephas-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elephas-biosciences-domain-security.yml
- group: design
  href: https://artifacts.apis.io/elephas-biosciences/errors/elephas-biosciences-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/elephas-biosciences-problem-types.yml
- group: design
  href: https://artifacts.apis.io/elephas-biosciences/conventions/elephas-biosciences-conventions.yml
  title: ''
  type: Conventions
  url: conventions/elephas-biosciences-conventions.yml
- group: design
  href: https://artifacts.apis.io/elephas-biosciences/conformance/elephas-biosciences-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elephas-biosciences-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/elephas-biosciences/plans/elephas-biosciences-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elephas-biosciences-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/elephas-biosciences/rate-limits/elephas-biosciences-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/elephas-biosciences-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/elephas-biosciences/llms/elephas-biosciences-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elephas-biosciences-llms.txt
- group: commercial
  href: https://artifacts.apis.io/elephas-biosciences/terms/elephas-biosciences-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/elephas-biosciences-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/elephas-biosciences/privacy/elephas-biosciences-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elephas-biosciences-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/elephas-biosciences/eligibility/elephas-biosciences-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/elephas-biosciences-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/elephas-biosciences/ai-preferences/elephas-biosciences-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/elephas-biosciences-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/elephas-biosciences/data-license/elephas-biosciences-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/elephas-biosciences-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: 'Elephas runs a real ASP.NET Core API at portal.elephasapis.com behind the Elephas Portal, but every path on it — including /swagger and /swagger/v1/swagger.json — answers HTTP 401 with a WWW-Authenticate: Bearer challenge, and tokens are only issuable to an existing Elephas tenant through Azure AD B2C, so the Swagger contract the service already generates is readable only by active customers.'
  evidence:
  - status: 401
    url: https://portal.elephasapis.com/swagger/v1/swagger.json
  - status: 401
    url: https://portal.elephasapis.com/swagger
  - status: 404
    url: https://elephas.com/developers
  - status: 404
    url: https://elephas.com/llms.txt
  - status: 200
    url: https://na.login.elephas.com/bf865bf1-740f-49ec-922c-9b2c233faa13/B2C_1A_SMART_HRD_SUSI/v2.0/.well-known/openid-configuration
  reason: customer-only-docs
  state: gated
created: '2026-08-12'
description: Elephas Biosciences Corporation is a Madison, Wisconsin precision-oncology company that builds elive, a first-in-class functional immune-profiling platform that measures how a patient's own live tumor tissue responds to immunotherapy. The platform combines elive Edge (an automated instrument that cuts core-needle biopsies into uniform 300-micron viable fragments), elive Gel (a proprietary hydrogel that preserves the native tumor microenvironment) and the elive Method (a sequential treatment and cytokine-analysis strategy) to return a functional response readout within roughly 72 hours of biopsy. Clinicians receive elive test reports through a secure, cloud-based web application; researchers and drug developers receive custom reports plus raw data for in-house analysis. The company raised a $40M Series B-2 in November 2025 to commercialize elive as a laboratory developed test. Its digital surface is the Elephas Portal (portal.elephas.com), an Angular single-page application backed
  by an ASP.NET Core API at portal.elephasapis.com that is authenticated with Azure AD B2C on the company-controlled na.login.elephas.com identity host. No public developer program, API reference or machine-readable contract is published.
image: https://elephas.com/hubfs/raw_assets/public/ele_2026/images/ele-logo-tagline.svg
layout: provider
modified: '2026-08-12'
name: Elephas Biosciences
nav: Providers
network: true
overview: 'Elephas Biosciences is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Life Sciences, Biotechnology, and Precision Oncology.


  Elephas Biosciences'' developer surface includes support, engineering blog, FAQ, authentication, and 24 more developer resources.'
plans:
- name: Elephas Biosciences Plans Pricing
  plan_count: 0
  slug: elephas-biosciences-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Elephas Biosciences Rate Limits
  slug: elephas-biosciences-rate-limits
scopes:
- name: Elephas Biosciences Scopes
  scope_count: 2
  slug: elephas-biosciences-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 12.1
      score: 22.5
      weight: 0.15
    base: 21.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.59
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 22.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elephas-biosciences/elephas-biosciences-2026-09-02T145335.png
security:
- kind: authentication
  name: Elephas Biosciences Authentication
  slug: elephas-biosciences-authentication
  summary_line: oauth2/openIdConnect/http · 2 schemes
- kind: domain-security
  name: Elephas Biosciences Domain Security
  slug: elephas-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elephas-biosciences
tags:
- Company
- Healthcare
- Life Sciences
- Biotechnology
- Precision Oncology
- Diagnostics
- Immunotherapy
- Clinical Research
- Laboratory
- Medical Devices
website: https://elephas.com/
---
