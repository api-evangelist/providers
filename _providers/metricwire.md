---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Production JSON API served from api.metricwire.com backing the Metricwire research data collection platform (studies, participants, schedules, survey responses, and passive/sensor data). No public Ope
  name: Metricwire API
  slug: metricwire-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://metricwire.com/blog/
- group: auth
  href: https://artifacts.apis.io/metricwire/security/metricwire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metricwire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metricwire.com/
- group: start
  title: ''
  type: Login
  url: https://app.metricwire.com/
- group: operate
  title: ''
  type: Support
  url: https://metricwire.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://metricwire.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metricwire.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.metricwire.com/
- group: auth
  title: ''
  type: Compliance
  url: https://metricwire.com/data-privacy-security-summary/
- group: design
  href: https://artifacts.apis.io/metricwire/conformance/metricwire-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metricwire-conformance.yml
- group: design
  href: https://artifacts.apis.io/metricwire/lifecycle/metricwire-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/metricwire-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/metricwire/llms/metricwire-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metricwire-llms.txt
- group: commercial
  href: https://artifacts.apis.io/metricwire/terms/metricwire-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/metricwire-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/metricwire/privacy/metricwire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/metricwire-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/metricwire/compliance/metricwire-compliance.yml
  title: ''
  type: Attestations
  url: compliance/metricwire-compliance.yml
- group: other
  href: https://artifacts.apis.io/metricwire/eligibility/metricwire-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/metricwire-eligibility.yml
created: '2026-07-17'
description: Metricwire is a real-world data collection platform for ecological momentary assessment (EMA), experience sampling (ESM), and digital-health research. It helps organizations measure real-world experiences to inform treatments, service offerings, and policies. Researchers design studies, schedule time- and event-based prompts, collect participant self-reports alongside passive sensor and wearable data through native iOS and Android apps, and export the results for analysis. The platform is used across clinical trials, behavioral and public-health research, and patient-reported outcome programs, with an emphasis on data privacy and security (ISO 27001, GDPR). A production JSON API is served from api.metricwire.com and a participant/researcher application from app.metricwire.com, though Metricwire does not currently publish an open developer portal or machine-readable API specification.
image: https://metricwire.com/wp-content/uploads/2016/12/mw_icon_512x512_iTunesArtwork-270x270.png
layout: provider
modified: '2026-10-06'
name: Metricwire
nav: Providers
network: true
overview: 'Metricwire is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research, Data Collection, Ecological Momentary Assessment, and Experience Sampling.


  Metricwire''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 22.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.14
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 23.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metricwire/metricwire-2026-08-07T172740.png
security:
- kind: domain-security
  name: Metricwire Domain Security
  slug: metricwire-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: metricwire
tags:
- Company
- Research
- Data Collection
- Ecological Momentary Assessment
- Experience Sampling
- Digital Health
- Clinical Trials
- Surveys
- Patient Reported Outcomes
- Mobile
website: https://metricwire.com/
---
