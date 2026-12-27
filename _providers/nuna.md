---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/nuna/security/nuna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuna-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nuna.com/
- group: company
  title: ''
  type: About
  url: https://www.nuna.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.nuna.com/press/
- group: operate
  title: ''
  type: Support
  url: https://www.nuna.com/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NunaInc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nuna.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nuna.com/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://www.nuna.com/get-started/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nuna-inc/
- group: auth
  href: https://artifacts.apis.io/nuna/security/nuna-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nuna-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nuna/security/nuna-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nuna-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nuna/security/nuna-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nuna-trust-center.yml
- group: auth
  title: ''
  type: Trust
  url: https://www.nuna.com/trust/
- group: auth
  href: https://artifacts.apis.io/nuna/security/nuna-trust-center.yml
  title: ''
  type: Compliance
  url: security/nuna-trust-center.yml
- group: design
  href: https://artifacts.apis.io/nuna/conformance/nuna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nuna-conformance.yml
- group: build
  href: https://artifacts.apis.io/nuna/packages/nuna-packages.yml
  title: ''
  type: Packages
  url: packages/nuna-packages.yml
- group: commercial
  href: https://artifacts.apis.io/nuna/plans/nuna-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nuna-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nuna/llms/nuna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nuna-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nuna/terms/nuna-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nuna-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nuna/privacy/nuna-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nuna-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nuna/compliance/nuna-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nuna-compliance.yml
- group: other
  href: https://artifacts.apis.io/nuna/eligibility/nuna-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nuna-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nuna/ai-preferences/nuna-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nuna-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nuna/data-license/nuna-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nuna-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: 'Nuna sells a consumer chronic-care mobile app and contracted enterprise health-data services, and ships no developer surface at all: api.nuna.com, developer.nuna.com and docs.nuna.com are all NXDOMAIN, every one of the 150 URLs in www.nuna.com/page-sitemap.xml is marketing, patient-app or legal content with no developer page among them, /openapi.json /swagger.json /api-docs /llms.txt and all eight probed /.well-known/ paths return 404, and the six public NunaInc GitHub repositories are internal build and data tooling containing no OpenAPI, AsyncAPI, GraphQL SDL or service .proto.'
  evidence:
  - status: 200
    url: https://www.nuna.com/page-sitemap.xml
  - status: 404
    url: https://www.nuna.com/openapi.json
  - status: 404
    url: https://www.nuna.com/.well-known/api-catalog
  - status: 404
    url: https://www.nuna.com/.well-known/agent-card.json
  - status: 0
    url: https://developer.nuna.com/
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Nuna Incorporated is a San Francisco healthcare data and technology company founded in 2010 by Jini Kim and David Chen. Nuna built the first national Medicaid claims dataset and data pipeline for the Centers for Medicare & Medicaid Services, and has since moved its consumer-facing product to an AI-powered chronic-care coaching app delivered through health plans, employers and provider systems such as Hill Physicians, Rush, Cleveland Clinic, Northwestern and Sanitas. Nuna sells to health plans, employers, government agencies and provider organizations rather than to developers: as of this profile the company publishes no public developer portal, API reference, or machine-readable API contract of any kind. Its public engineering output is a small set of open-source internal tooling repositories under the NunaInc GitHub organization, and its public security posture is documented through a Vanta-hosted trust center covering SOC 2 Type II and HIPAA/HITECH.'
image: https://www.nuna.com/wp-content/uploads/2025/08/nuna-logo.svg
layout: provider
modified: '2026-08-26'
name: Nuna
nav: Providers
network: true
overview: 'Nuna is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Data, Medicaid, and Medicare.


  Nuna''s developer surface includes engineering blog, support, signup flow, and 22 more developer resources.'
plans:
- name: Nuna Plans Pricing
  plan_count: 0
  slug: nuna-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 12.1
      score: 23.7
      weight: 0.15
    base: 22.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.92
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 23.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitech
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nuna/nuna-2026-09-02T150814.png
security:
- kind: domain-security
  name: Nuna Domain Security
  slug: nuna-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nuna Vulnerability Disclosure
  slug: nuna-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Nuna Trust Center
  slug: nuna-trust-center
  summary_line: SOC 2 Type II, HIPAA, HITECH
slug: nuna
tags:
- Company
- Healthcare
- Health Data
- Medicaid
- Medicare
- Analytics
- Chronic Care
- Digital Health
- Artificial Intelligence
- Mobile
website: https://www.nuna.com/
---
