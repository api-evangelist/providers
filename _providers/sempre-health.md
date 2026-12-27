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
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.semprehealth.com/feed/
- group: auth
  href: https://artifacts.apis.io/sempre-health/security/sempre-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sempre-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.semprehealth.com/
- group: operate
  title: ''
  type: Support
  url: https://www.semprehealth.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.semprehealth.com/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/semprehealth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.semprehealth.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.semprehealth.com/privacy/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/sempre-health-stock
- group: agent
  href: https://artifacts.apis.io/sempre-health/llms/sempre-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sempre-health-llms.txt
- group: build
  href: https://artifacts.apis.io/sempre-health/packages/sempre-health-packages.yml
  title: ''
  type: Packages
  url: packages/sempre-health-packages.yml
- group: design
  href: https://artifacts.apis.io/sempre-health/conformance/sempre-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sempre-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sempre-health/conformance/sempre-health-conformance.yml
  title: ''
  type: Compliance
  url: conformance/sempre-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sempre-health/security/sempre-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sempre-health-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/sempre-health/plans/sempre-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sempre-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sempre-health/rate-limits/sempre-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sempre-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sempre-health/terms/sempre-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sempre-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sempre-health/privacy/sempre-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sempre-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sempre-health/compliance/sempre-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sempre-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/sempre-health/eligibility/sempre-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sempre-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sempre-health/ai-preferences/sempre-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sempre-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sempre-health/data-license/sempre-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sempre-health-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Sempre Health markets no API at all - /developers, /developer, /api, /apis, /docs, /integrations and /partners are all HTTP 404 on the WordPress corporate site, its own health-plans page describes payer integration as the plan sharing a list of eligible members rather than as an API, and the one docs host that exists, docs.semprehealth.com, sits on Netlify and returned HTTP 429 with an empty body to every request from two separate networks while being indexed by no search engine.
  evidence:
  - status: 404
    url: https://www.semprehealth.com/developers
  - status: 404
    url: https://www.semprehealth.com/api
  - status: 404
    url: https://www.semprehealth.com/openapi.json
  - status: 429
    url: https://docs.semprehealth.com/
  - status: 200
    url: https://eligibility.semprehealth.com/.well-known/agent-card.json
  - status: 404
    url: https://pypi.org/pypi/semprehealth/json
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Sempre Health is a San Francisco based digital health company, founded in 2015, that operates a behavior-based dynamic pricing platform for prescription medications. Working with health plans, pharmacy benefit managers and pharmaceutical manufacturers, it enrolls covered members and adjusts their copay at the point of fill through SMS outreach: the more consistently a member refills on time, the deeper the discount. The company reports more than 19 payer and PBM partners covering roughly 60% of commercially insured lives in the United States, availability at retail pharmacies in all 50 states, and HITRUST certification alongside a signed BAA with each plan. As of this profile Sempre Health publishes no public developer program, API reference, or machine-readable API contract; its own health-plans page describes payer integration as sharing a list of eligible members rather than as an API.'
image: https://www.semprehealth.com/wp-content/uploads/2022/01/cropped-SempreHealthFavicon-192x192-1.png
layout: provider
modified: '2026-10-06'
name: Sempre Health
nav: Providers
network: true
overview: 'Sempre Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Pharmacy.


  Sempre Health''s developer surface includes support, engineering blog, and 20 more developer resources.'
plans:
- name: Sempre Health Plans Pricing
  plan_count: 0
  slug: sempre-health-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Sempre Health Rate Limits
  slug: sempre-health-rate-limits
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 12.1
      score: 17.0
      weight: 0.15
    base: 18.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.54
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 19.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sempre-health/sempre-health-2026-09-02T154832.png
security:
- kind: domain-security
  name: Sempre Health Domain Security
  slug: sempre-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Sempre Health Vulnerability Disclosure
  slug: sempre-health-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Sempre Health Trust Center
  slug: sempre-health-trust-center
  summary_line: HITRUST, HIPAA Business Associate Agreement (BAA)
slug: sempre-health
tags:
- Company
- Health
- Healthcare
- Digital Health
- Pharmacy
- Pharmacy Benefits
- Prescriptions
- Medication Adherence
- Patient Engagement
- Health Plans
- SMS
website: https://www.semprehealth.com/
---
