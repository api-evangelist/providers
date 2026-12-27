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
    dynamic_client_registration: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.humanlongevity.com/press/
- group: auth
  href: https://artifacts.apis.io/human-longevity/security/human-longevity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/human-longevity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.humanlongevity.com/
- group: operate
  title: ''
  type: Support
  url: https://www.humanlongevity.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.humanlongevity.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.humanlongevity.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://portal.humanlongevity.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/humanlongevity
- group: agent
  href: https://artifacts.apis.io/human-longevity/llms/human-longevity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/human-longevity-llms.txt
- group: agent
  href: https://artifacts.apis.io/human-longevity/well-known/human-longevity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/human-longevity-well-known.yml
- group: auth
  href: https://artifacts.apis.io/human-longevity/authentication/human-longevity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/human-longevity-authentication.yml
- group: auth
  href: https://artifacts.apis.io/human-longevity/scopes/human-longevity-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/human-longevity-scopes.yml
- group: design
  href: https://artifacts.apis.io/human-longevity/conformance/human-longevity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/human-longevity-conformance.yml
- group: auth
  href: https://artifacts.apis.io/human-longevity/conformance/human-longevity-conformance.yml
  title: ''
  type: Compliance
  url: conformance/human-longevity-conformance.yml
- group: build
  href: https://artifacts.apis.io/human-longevity/packages/human-longevity-packages.yml
  title: ''
  type: Packages
  url: packages/human-longevity-packages.yml
- group: commercial
  href: https://artifacts.apis.io/human-longevity/plans/human-longevity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/human-longevity-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.humanlongevity.com/programs/
- group: commercial
  href: https://artifacts.apis.io/human-longevity/terms/human-longevity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/human-longevity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/human-longevity/privacy/human-longevity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/human-longevity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/human-longevity/eligibility/human-longevity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/human-longevity-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/human-longevity/data-license/human-longevity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/human-longevity-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: Human Longevity ships software only as an end-user clinic product — the HLI app and an Auth0-gated client portal — so /developers, /api and every OpenAPI/Swagger path on www.humanlongevity.com return 404 while the only machine-readable documents the company serves are an llms.txt marketing site map and the OpenID Connect discovery document for its own portal login.
  evidence:
  - status: 404
    url: https://www.humanlongevity.com/developers
  - status: 404
    url: https://www.humanlongevity.com/openapi.json
  - status: 200
    url: https://www.humanlongevity.com/llms.txt
  - status: 200
    url: https://auth.humanlongevity.com/.well-known/openid-configuration
  - status: 200
    url: https://portal.humanlongevity.com/
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: Human Longevity, Inc. (HLI) is a San Diego based precision-health company founded in 2013 by Dr. J. Craig Venter, the scientist who led the first sequencing of the human genome. HLI operates clinics in San Diego and South San Francisco that deliver an executive health assessment combining whole-body and brain MRI, coronary CT angiography with FDA-cleared Cleerly AI plaque analysis, clinical-grade whole genome sequencing of all 6.4 billion base pairs in a CLIA-certified lab, and 120+ blood biomarkers, all interpreted by the company's proprietary Longevity AI models against a reference set of more than 50,000 sequenced genomes. Results are delivered to clients through the HLI mobile app and an Auth0-protected client portal. HLI publishes no public developer program, API reference, or machine-readable API contract; its software is shipped only as an end-user product to clinic clients.
image: https://www.humanlongevity.com/logo-mark-black.png
layout: provider
modified: '2026-10-06'
name: Human Longevity
nav: Providers
network: true
overview: 'Human Longevity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Genomics, and Precision Medicine.


  Human Longevity''s developer surface includes engineering blog, support, authentication, pricing, and 17 more developer resources.'
plans:
- name: Human Longevity Plans Pricing
  plan_count: 0
  slug: human-longevity-plans-pricing
random_paper: 15
scopes:
- name: Human Longevity Scopes
  scope_count: 14
  slug: human-longevity-scopes
  summary_line: 14 scopes
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.03
      facet: regulatory
      mean: 12.1
      score: 25.6
      weight: 0.15
    base: 23.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.15
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 25.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/human-longevity/human-longevity-2026-09-02T145752.png
security:
- kind: authentication
  name: Human Longevity Authentication
  slug: human-longevity-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Human Longevity Domain Security
  slug: human-longevity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: human-longevity
tags:
- Company
- Health
- Healthcare
- Genomics
- Precision Medicine
- Diagnostics
- Artificial Intelligence
- Longevity
- Life Sciences
- Medical Imaging
website: https://www.humanlongevity.com/
---
