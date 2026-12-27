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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/happy-health/plans/happy-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/happy-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/happy-health/rate-limits/happy-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/happy-health-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/happy-health/conformance/happy-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/happy-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/happy-health/conformance/happy-health-conformance.yml
  title: ''
  type: Compliance
  url: conformance/happy-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/happy-health/llms/happy-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/happy-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/happy-health/security/happy-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/happy-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.happysleep.com/
- group: operate
  title: ''
  type: Support
  url: https://support.happysleep.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.happysleep.com/select-billing-method
- group: start
  title: ''
  type: SignUp
  url: https://www.happysleep.com/select-billing-method
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.happysleep.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.happysleep.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/happy-health
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/happyhealthinc/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/happy-health_stock/
- group: commercial
  href: https://artifacts.apis.io/happy-health/terms/happy-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/happy-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/happy-health/privacy/happy-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/happy-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/happy-health/eligibility/happy-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/happy-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/happy-health/ai-preferences/happy-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/happy-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/happy-health/data-license/happy-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/happy-health-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: Happy Health's own technology page advertises "Cloud integration and SDK available" and SMART on FHIR data exchange, and the Happy Ring clinical microsite advertises eClinical/EDC and EHR integration, but there is no developer site to read — docs., developer. and portal. happysleep.com are wildcard catch-alls that 302 into the consumer checkout funnel, the api.happysleep.com origin returns 403 AccessDenied on every path, and the only route to the integration surface is a "Request a Demo" form.
  evidence:
  - status: 200
    url: https://www.happysleep.com/tech
  - status: 302
    url: https://developer.happysleep.com/docs
  - status: 403
    url: https://api.happysleep.com/openapi.json
  - status: 200
    url: https://happyring.fiftyseven.co/clinical-trials.html
  - status: 404
    url: https://www.happysleep.com/.well-known/agent-card.json
  reason: sales-gate
  state: gated
created: '2026-08-22'
description: Happy Health, Inc. is an Austin, Texas digital health company behind the Happy Ring — an FDA-cleared, clinical-grade smart ring — and Happy Sleep, its at-home sleep-testing and sleep-apnea care service. The ring passively measures brain and body biomarkers using four LEDs, four electrodes, a three-axis accelerometer and two temperature sensors, capturing electrodermal activity, blood oxygen, pulse rate, heart-rate variability, respiratory rate, peripheral skin temperature and movement, and streams them over Bluetooth to the Happy Sleep app for clinician and researcher review. The company markets the platform to clinical-trial sponsors, provider groups and researchers with claims of cloud integration, an available SDK, eClinical/EDC and EHR integration, and SMART on FHIR interoperability — but publishes no public developer portal, API reference, SDK package or machine-readable specification, so none of that integration surface is reachable or evaluable without a sales conversation.
image: https://cdn.prod.website-files.com/66e82d3d92a4258c329c7664/670e1e48919ef3c2db43f90d_256x256.png
layout: provider
modified: '2026-08-22'
name: Happy Health
nav: Providers
network: true
overview: 'Happy Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Wearables.


  Happy Health''s developer surface includes support, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Happy Health Plans Pricing
  plan_count: 0
  slug: happy-health-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Happy Health Rate Limits
  slug: happy-health-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 20.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.51
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 20.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: coppa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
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
screenshot: https://apis.io/screenshots/happy-health/happy-health-2026-09-02T145702.png
security:
- kind: domain-security
  name: Happy Health Domain Security
  slug: happy-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: happy-health
tags:
- Company
- Health
- Healthcare
- Digital Health
- Wearables
- Remote Patient Monitoring
- Sleep
- Medical Devices
- Clinical Trials
- Consumer Health
website: https://www.happysleep.com/
---
