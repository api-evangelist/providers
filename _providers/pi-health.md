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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/pi-health/security/pi-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pi-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pihealth.ai/
- group: company
  title: ''
  type: About
  url: https://www.pihealth.ai/company
- group: operate
  title: ''
  type: Support
  url: https://www.pihealth.ai/contact
- group: company
  title: ''
  type: Press
  url: https://www.pihealth.ai/press
- group: start
  title: ''
  type: SignUp
  url: https://www.pihealth.ai/request-a-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pihealth.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pihealth.ai/terms-of-use
- group: commercial
  title: ''
  type: Legal
  url: https://www.pihealth.ai/legal
- group: commercial
  href: https://artifacts.apis.io/pi-health/terms/pi-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pi-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pi-health/privacy/pi-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pi-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pi-health/eligibility/pi-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pi-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pi-health/ai-preferences/pi-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pi-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pi-health/data-license/pi-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pi-health-data-license.yml
created: '2026-07-17'
description: Pi Health is an AI-native clinical trial technology company and contract research organization (CRO) building FICS, a unified operating system for oncology and global clinical trials. Its platform consolidates traditionally fragmented systems — Electronic Data Capture (EDC), Clinical Trial Management System (CTMS), electronic Trial Master File (eTMF), electronic Investigator Site File (eISF), and an EMR-to-EDC Orchestrator — into a single AI-validated master record spanning study startup through closeout. Pi Health pairs the platform with CRO services and a global research network with oncology sites across the US, Brazil, Australia, and India. As of this profile the company exposes no public developer API, SDK, or documentation surface; this remains an identity profile in the API Evangelist network awaiting a public API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pi-health.png
layout: provider
modified: '2026-07-20'
name: Pi Health
nav: Providers
network: true
overview: 'Pi Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Clinical Research, Healthcare, and Life Sciences.


  Pi Health''s developer surface includes support, signup flow, legal docs, and 11 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 14.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pi-health/pi-health-2026-09-02T151209.png
security:
- kind: domain-security
  name: Pi Health Domain Security
  slug: pi-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pi-health
tags:
- Company
- Clinical Trials
- Clinical Research
- Healthcare
- Life Sciences
- Oncology
- Contract Research Organization
- EDC
- CTMS
- Artificial Intelligence
website: https://www.pihealth.ai/
---
