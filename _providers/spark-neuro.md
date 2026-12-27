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
- group: auth
  href: https://artifacts.apis.io/spark-neuro/security/spark-neuro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spark-neuro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparkneuro.com/
- group: company
  title: ''
  type: About
  url: https://sparkneuro.com/about/
- group: operate
  title: ''
  type: Support
  url: https://sparkneuro.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sparkneuro.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sparkneuro.com/terms-conditions/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spark-neuro
- group: agent
  href: https://artifacts.apis.io/spark-neuro/llms/spark-neuro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spark-neuro-llms.txt
- group: commercial
  href: https://artifacts.apis.io/spark-neuro/plans/spark-neuro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spark-neuro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spark-neuro/rate-limits/spark-neuro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spark-neuro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spark-neuro/terms/spark-neuro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spark-neuro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spark-neuro/privacy/spark-neuro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spark-neuro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spark-neuro/eligibility/spark-neuro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spark-neuro-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/spark-neuro/data-license/spark-neuro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spark-neuro-data-license.yml
coverage:
  checked: '2026-08-28'
  detail: SPARK Neuro sells EEG-plus-AI diagnostics and neuro-analytics as a delivered enterprise product with no developer-facing side at all — sparkneuro.com is a nine-page WordPress site whose /developers, /api and /docs paths 404, sparkpredict.ai is a static landing page whose only interactive element is a Formspree demo form, and the one API-named host the company owns, api.sparkneuro.com, resolves in DNS but answers 502 Bad Gateway on every path.
  evidence:
  - status: 404
    url: https://sparkneuro.com/developers
  - status: 404
    url: https://sparkneuro.com/openapi.json
  - status: 502
    url: https://api.sparkneuro.com/
  - status: 404
    url: https://sparkpredict.ai/openapi.json
  - status: 404
    url: https://sparkneuro.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-28'
description: SPARK Neuro is a New York City neuroscience company that quantifies brain data with EEG and machine learning, for both clinical care and commercial audience measurement. Its clinical arm, SPARK Medical, pairs FDA-cleared EEG hardware with deep-learning models to produce objective biomarkers for Alzheimer's disease, traumatic brain injury and concussion, Parkinson's disease, ALS, and mental-health conditions, and ships a push-button test-and-report software platform aimed at clinicians, researchers and pharmaceutical trial operations. Its commercial arm, Spark MEDIA, applies the same biometric measurement to advertising and entertainment, reading emotional and attentional response to content. A third product, Spark Predict, is a conversational analytics interface over the company's healthcare claims intelligence engine, marketed to payers and providers. The company was founded by CEO Spencer Gerrol and has raised more than $35M. SPARK Neuro publishes no public developer program,
  API reference, or machine-readable contract; its software reaches customers as a delivered product rather than as an API.
image: https://sparkneuro.com/wp-content/uploads/2024/02/cropped-SPARKNEURO-RGB-Color-black-text.png
layout: provider
modified: '2026-08-28'
name: SPARK Neuro
nav: Providers
network: true
overview: 'SPARK Neuro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Neuroscience, Neurotechnology, Healthcare, and Medical Devices.


  SPARK Neuro''s developer surface includes support and 13 more developer resources.'
plans:
- name: SPARK Neuro Plans Pricing
  plan_count: 0
  slug: spark-neuro-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: SPARK Neuro Rate Limits
  slug: spark-neuro-rate-limits
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.86
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spark-neuro/spark-neuro-2026-09-02T160331.png
security:
- kind: domain-security
  name: SPARK Neuro Domain Security
  slug: spark-neuro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spark-neuro
tags:
- Company
- Neuroscience
- Neurotechnology
- Healthcare
- Medical Devices
- EEG
- Artificial Intelligence
- Diagnostics
- Clinical Trials
- Advertising
website: https://sparkneuro.com/
---
