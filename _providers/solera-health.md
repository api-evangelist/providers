---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 1
apis:
- description: A live Azure API Management gateway operated by Solera Health on its own api.soleranetwork.com domain, used for payer, employer and digital-health-partner integrations into the HALO platform. Every an
  name: Solera Health Integrations API
  slug: solera-health-integrations-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.soleranetwork.com/
- group: company
  title: ''
  type: Blog
  url: https://www.soleranetwork.com/news-and-updates
- group: operate
  title: ''
  type: Support
  url: https://www.soleranetwork.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.gosolera.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.soleranetwork.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.soleranetwork.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.soleranetwork.com/trust-center
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SoleraHealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/solera-health
- group: auth
  href: https://artifacts.apis.io/solera-health/security/solera-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solera-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/solera-health/security/solera-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/solera-health-trust-center.yml
- group: design
  href: https://artifacts.apis.io/solera-health/conformance/solera-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solera-health-conformance.yml
- group: build
  href: https://artifacts.apis.io/solera-health/packages/solera-health-packages.yml
  title: ''
  type: Packages
  url: packages/solera-health-packages.yml
- group: design
  href: https://artifacts.apis.io/solera-health/lifecycle/solera-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/solera-health-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/solera-health/plans/solera-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solera-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/solera-health/rate-limits/solera-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solera-health-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/solera-health/llms/solera-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solera-health-llms.txt
- group: commercial
  href: https://artifacts.apis.io/solera-health/terms/solera-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/solera-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/solera-health/privacy/solera-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solera-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/solera-health/compliance/solera-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/solera-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/solera-health/eligibility/solera-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/solera-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/solera-health/ai-preferences/solera-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/solera-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/solera-health/data-license/solera-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/solera-health-data-license.yml
coverage:
  checked: '2026-08-28'
  detail: api.soleranetwork.com is a live Azure API Management gateway on Solera Health's own domain, but its developer portal at solera-api-gateway.developer.azure-api.net still serves Azure's default "The content hasn't been published yet" placeholder, so the reference and spec exist only inside a signed payer or digital-health-partner integration and every anonymous path returns the APIM JSON 404.
  evidence:
  - status: 200
    url: https://solera-api-gateway.developer.azure-api.net/
  - status: 404
    url: https://api.soleranetwork.com/openapi.json
  - status: 404
    url: https://api.soleranetwork.com/swagger.json
  - status: 404
    url: https://www.soleranetwork.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-08-28'
description: Solera Health is a Phoenix, Arizona based preventive-care benefits manager that acts as a single integration point between health plans, employers and a curated network of non-clinical digital health providers. Its HALO omni-condition management platform lets a payer or employer contract, configure, enroll and report across eight condition networks - weight management, diabetes prevention and management, hypertension, behavioral and mental health, musculoskeletal, tobacco cessation, women's health and digestive health - spanning 25+ partner point solutions including Calm, Headspace, Lyra Health, Sword Health, WeightWatchers and Dario Health, alongside customer contracted solutions Solera did not source. Solera operates an Azure API Management gateway on its own domain for those partner and payer integrations, but publishes no public developer portal, API reference or machine-readable contract.
image: https://cdn.prod.website-files.com/66a2aeab52cd6404170ea41b/66c8b934c5e0cc64b9bbd10c_Solera.svg
layout: provider
modified: '2026-08-28'
name: Solera Health
nav: Providers
network: true
overview: 'Solera Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Benefits.


  Solera Health''s developer surface includes engineering blog, support, signup flow, and 20 more developer resources.'
plans:
- name: Solera Health Plans Pricing
  plan_count: 0
  slug: solera-health-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Solera Health Rate Limits
  slug: solera-health-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 22.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.2
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 23.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/solera-health/solera-health-2026-09-02T160118.png
security:
- kind: domain-security
  name: Solera Health Domain Security
  slug: solera-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Solera Health Trust Center
  slug: solera-health-trust-center
  summary_line: SOC 2 Type 2, HITRUST CSF Certified (r2), HIPAA, FIPS 140-2 (key management)
slug: solera-health
tags:
- Company
- Health
- Healthcare
- Digital Health
- Benefits
- Employee Benefits
- Health Plans
- Payers
- Provider Network
- Chronic Condition Management
- Preventive Care
- Telehealth
website: https://www.soleranetwork.com/
---
