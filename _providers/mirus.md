---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
- group: commercial
  href: https://artifacts.apis.io/mirus/plans/mirus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mirus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mirus/rate-limits/mirus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mirus-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/mirus/security/mirus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mirus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mirusmed.com/
- group: company
  title: ''
  type: Blog
  url: https://www.mirusmed.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mirusmed.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.mirusmed.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mirusmed.com/wp-content/uploads/2021/10/MiRus-Privacy-Policy.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mirusmed.com/wp-content/uploads/2021/10/MiRus-Terms-of-Use-Policy.pdf
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/mirus_stock/
- group: design
  href: https://artifacts.apis.io/mirus/conformance/mirus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mirus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mirus/llms/mirus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mirus-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mirus/terms/mirus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mirus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mirus/privacy/mirus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mirus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mirus/eligibility/mirus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mirus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mirus/ai-preferences/mirus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mirus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mirus/data-license/mirus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mirus-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: 'Every route of the GALILEO / "Mirus Analytics" backend at rpm.mirusmed.com/api/ — including its FHIR endpoint and the /api/v1/fhir/metadata CapabilityStatement — answers 401 with WWW-Authenticate: Bearer to anonymous callers, and MiRus publishes no developer portal, reference, OpenAPI, SDK or .well-known document anywhere else on its public surface.'
  evidence:
  - status: 401
    url: https://rpm.mirusmed.com/api/v1/fhir
  - status: 401
    url: https://rpm.mirusmed.com/api/v1/fhir/metadata
  - status: 401
    url: https://rpm.mirusmed.com/api/openapi.json
  - status: 404
    url: https://www.mirusmed.com/.well-known/api-catalog
  - status: 404
    url: https://rpm.mirusmed.com/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-08-25'
description: 'MiRus is a Marietta, Georgia life sciences company founded in 2015 that develops and commercializes implants and procedural solutions built on MoRe, its proprietary molybdenum-rhenium superalloy, for spine, orthopaedic and structural heart disease. Its FDA-cleared portfolio spans the Europa pedicle screw system, CYGNUS MoRe anterior cervical plating, 3DR printed interbody and corpectomy systems, the Atlas foot-and-ankle plating line, and the Siegel transcatheter aortic valve, alongside GALILEO — a spine-focused surgical planning, intra-operative alignment measurement and remote physiologic monitoring platform delivered to clinicians as the "Mirus Analytics" web application at rpm.mirusmed.com. MiRus publishes no public developer program: the GALILEO backend, which includes a FHIR route, is bearer/Cognito authenticated and answers 401 on every path, and no OpenAPI, SDK, reference or developer portal is published anywhere on its public surface.'
image: https://www.mirusmed.com/wp-content/uploads/2021/07/MiRus_mixed_with-metal-clipping-mask.png
layout: provider
modified: '2026-08-25'
name: MiRus
nav: Providers
network: true
overview: 'MiRus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Life Sciences, and Spine.


  MiRus'' developer surface includes engineering blog, support, and 15 more developer resources.'
plans:
- name: MiRus Plans Pricing
  plan_count: 0
  slug: mirus-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: MiRus Rate Limits
  slug: mirus-rate-limits
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 11.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.81
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mirus/mirus-2026-09-02T150552.png
security:
- kind: authentication
  name: MiRus Authentication
  slug: mirus-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MiRus Domain Security
  slug: mirus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mirus
tags:
- Company
- Medical Devices
- Healthcare
- Life Sciences
- Spine
- Orthopaedics
- Structural Heart
- Remote Patient Monitoring
- Medical Implants
- Surgical Planning
website: https://www.mirusmed.com/
---
