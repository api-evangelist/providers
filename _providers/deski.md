---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/deski/rate-limits/deski-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deski-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/deski/security/deski-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deski-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heartfocus.ai/
- group: other
  title: HeartFocus
  type: Product
  url: https://www.heartfocus.ai/product
- group: other
  title: HeartFocus Link
  type: Product
  url: https://www.heartfocus.ai/heartfocus-link
- group: other
  title: POCUS HeartFocus Certification
  type: Product
  url: https://www.heartfocus.ai/pocus-heartfocus-certification
- group: docs
  title: User manuals (electronic instructions for use)
  type: Documentation
  url: https://www.heartfocus.ai/user-manuals
- group: operate
  title: FAQ - HeartFocus
  type: FAQ
  url: https://www.heartfocus.ai/faq-heartfocus
- group: operate
  title: FAQ - HeartFocus Link
  type: FAQ
  url: https://www.heartfocus.ai/faq-heartfocus-link
- group: learn
  title: ''
  type: Training
  url: https://www.heartfocus.ai/training
- group: commercial
  title: ''
  type: Pricing
  url: https://www.heartfocus.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/deski/plans/deski-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deski-plans-pricing.yml
- group: start
  title: ''
  type: SignUp
  url: https://portal.heartfocus.ai/signup
- group: start
  title: ''
  type: Login
  url: https://portal.heartfocus.ai/login
- group: operate
  title: ''
  type: Support
  url: https://www.heartfocus.ai/contact-us
- group: company
  title: News
  type: Blog
  url: https://www.heartfocus.ai/news
- group: other
  title: ''
  type: Whitepapers
  url: https://www.heartfocus.ai/white-papers-and-publications
- group: commercial
  title: HeartFocus Software License Agreement
  type: TermsOfService
  url: https://www.heartfocus.ai/heartfocus-software-license-agreement
- group: commercial
  title: Portal Terms and Conditions
  type: TermsOfService
  url: https://www.heartfocus.ai/portal-terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heartfocus.ai/privacy-policy
- group: auth
  title: Coordinated Vulnerability Disclosure (CVD)
  type: Security
  url: https://www.heartfocus.ai/security/cvd
- group: auth
  href: https://artifacts.apis.io/deski/security/deski-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deski-vulnerability-disclosure.yml
- group: auth
  title: HIPAA & HBNR Applicability Statement
  type: Compliance
  url: https://www.heartfocus.ai/hipaa-hbnr-applicability-statement
- group: design
  href: https://artifacts.apis.io/deski/conformance/deski-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deski-conformance.yml
- group: design
  href: https://artifacts.apis.io/deski/lifecycle/deski-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deski-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/deski/llms/deski-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deski-llms.txt
- group: company
  title: ''
  type: Careers
  url: https://www.heartfocus.ai/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.heartfocus.ai/contact-us
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.heartfocus.ai/legal-information
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deski/
- group: commercial
  href: https://artifacts.apis.io/deski/terms/deski-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deski-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deski/privacy/deski-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deski-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deski/eligibility/deski-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deski-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/deski/data-license/deski-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/deski-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: 'DESKi ships regulated end-user software, not a platform: HeartFocus is an FDA-cleared iPhone/iPad app whose only machine-facing interface is a DICOM push to a PACS the customer configures in-app, and the DICOM conformance statement that would describe it is available only by emailing support@deski.ai — /openapi.json, /graphql, /llms.txt and every /.well-known/* path return a real 404 on www.heartfocus.ai and deski.ai, api./developer./link.heartfocus.ai do not resolve in DNS, docs.heartfocus.ai is an S3 bucket returning 403 AccessDenied, and portal.heartfocus.ai is a licence-management SPA that answers 200 with the same 467-byte HTML shell for every path probed.'
  evidence:
  - status: 404
    url: https://www.heartfocus.ai/openapi.json
  - status: 404
    url: https://www.heartfocus.ai/graphql
  - status: 404
    url: https://www.heartfocus.ai/llms.txt
  - status: 404
    url: https://www.heartfocus.ai/.well-known/agent-card.json
  - status: 404
    url: https://www.heartfocus.ai/.well-known/security.txt
  - status: 404
    url: https://deski.ai/.well-known/agent.json
  - status: 403
    url: https://docs.heartfocus.ai/
  - status: 200
    url: https://portal.heartfocus.ai/openapi.json
  - status: 200
    url: https://www.heartfocus.ai/security/cvd
  - status: 200
    url: https://www.heartfocus.ai/pricing
  reason: no-developer-program
  state: none
created: '2026-08-17'
description: 'DESKi is a French medical-device software company founded in 2016 in Bordeaux by brothers Bertrand and Olivier Moal, trading publicly under its HeartFocus brand. Its flagship product, HeartFocus, is an FDA-cleared AI cardiac imaging app that runs on iPhone and iPad with Butterfly Network iQ+ and iQ3 handheld ultrasound probes, giving any healthcare professional real-time probe guidance, automatic diagnostic-quality clip recording and live view validation across the 10 standard transthoracic echocardiographic views (PLAX, PSAX-AV, PSAX-MV, PSAX-PM, A4C, A5C, A2C, A3C, SC-4C, SC-IVC). A second product, HeartFocus Link, adds the same AI guidance to existing cart-based ultrasound systems from GE HealthCare, Philips, Siemens Healthineers, Mindray, FUJIFILM Sonosite, Samsung and Canon over a plain HDMI capture path, for education and training only. DESKi holds two FDA 510(k) clearances (K242807, 2025-04-04; K260780, 2026-06-03, product code QJU) and publishes a Coordinated Vulnerability
  Disclosure process, a HIPAA & HBNR applicability statement, per-probe list pricing and dated electronic instructions for use. Its only machine-facing integration surface is DICOM: exams are transferred from the mobile app to a customer-configured PACS server (server and client AE titles, host, port, optional TLS), and the DICOM conformance statement and CycloneDX SBOM are available only by emailing support. DESKi publishes no public REST or GraphQL API, no OpenAPI or AsyncAPI specification, no SDK, no CLI, no MCP server and no developer portal; portal.heartfocus.ai is a customer licence-management application, not a developer surface.'
image: https://cdn.prod.website-files.com/6634a89a6fab56ada55e9d51/67b5d8e31ab3b8fe2d8e6bd2_DESKi%20Logo.png
layout: provider
modified: '2026-08-17'
name: DESKi
nav: Providers
network: true
overview: 'DESKi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Medical Imaging, Cardiology, and Ultrasound.


  DESKi''s developer surface includes documentation, FAQ, training material, pricing, signup flow, support, engineering blog, and 27 more developer resources.'
plans:
- name: DESKi Plans Pricing
  plan_count: 3
  slug: deski-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: DESKi Rate Limits
  slug: deski-rate-limits
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.58
      facet: regulatory
      mean: 12.1
      score: 29.3
      weight: 0.15
    base: 26.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.84
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 28.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deski/deski-2026-09-02T145230.png
security:
- kind: domain-security
  name: DESKi Domain Security
  slug: deski-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DESKi Vulnerability Disclosure
  slug: deski-vulnerability-disclosure
  summary_line: contact published
slug: deski
tags:
- Company
- Health Tech
- Medical Imaging
- Cardiology
- Ultrasound
- Point-of-Care Ultrasound
- Artificial Intelligence
- Medical Devices
- DICOM
- France
website: https://www.heartfocus.ai/
---
