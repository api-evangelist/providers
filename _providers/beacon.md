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
  href: https://artifacts.apis.io/beacon/security/beacon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beacon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beacon.bio/
- group: company
  title: ''
  type: About
  url: https://beacon.bio/about
- group: docs
  title: ''
  type: Documentation
  url: https://beacon-biosignals.github.io/Onda.jl/dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/beacon-biosignals
- group: other
  title: ''
  type: OpenSource
  url: https://beacon.bio/open-source-software
- group: company
  title: ''
  type: Blog
  url: https://beacon.bio/news
- group: operate
  title: ''
  type: Support
  url: https://beacon.bio/contact
- group: start
  title: ''
  type: Login
  url: https://app.beacon.bio/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beacon.bio/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.beacon.bio/privacy
- group: company
  title: ''
  type: Careers
  url: https://beacon.bio/careers
- group: build
  href: https://artifacts.apis.io/beacon/packages/beacon-packages.yml
  title: ''
  type: Packages
  url: packages/beacon-packages.yml
- group: build
  href: https://artifacts.apis.io/beacon/packages/beacon-packages.yml
  title: ''
  type: SDKs
  url: packages/beacon-packages.yml
- group: operate
  href: https://artifacts.apis.io/beacon/changelog/beacon-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/beacon-changelog.yml
- group: agent
  href: https://artifacts.apis.io/beacon/well-known/beacon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beacon-well-known.yml
- group: agent
  href: https://artifacts.apis.io/beacon/llms/beacon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beacon-llms.txt
- group: design
  href: https://artifacts.apis.io/beacon/conformance/beacon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beacon-conformance.yml
- group: auth
  href: https://artifacts.apis.io/beacon/conformance/beacon-conformance.yml
  title: ''
  type: Compliance
  url: conformance/beacon-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/beacon/terms/beacon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beacon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beacon/privacy/beacon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beacon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beacon/eligibility/beacon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beacon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beacon/ai-preferences/beacon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beacon-ai-preferences.yml
created: '2026-07-17'
description: 'Beacon Biosignals is a neurotechnology company applying machine learning to EEG (electroencephalography) to advance precision medicine for conditions affecting the brain. Founded in 2019 by Jacob Donoghue (MD, PhD) and Jarrett Revels, the company operates two lines of business: a life-sciences platform that collects, integrates and analyzes EEG across drug development and clinical trials (over 2 million hours of EEG processed across 40+ trials), and a home sleep testing business built on the SleepView Monitor and SleepView Direct platforms (500,000+ home sleep tests completed). Beacon acquired CleveMed in April 2025, and its Dreem 3S was authorized by the FDA in December 2024 as the first sleep wearable cleared with a predetermined change control plan. Beacon publishes no public REST API or developer portal; its public technical surface is a substantial open-source Julia ecosystem under the beacon-biosignals GitHub organization, including the Onda signal-data format, the Legolas
  schema framework, EDF.jl and Lighthouse.jl. Backed by General Catalyst, GV, Takeda, S32 and Innoviva.'
image: https://framerusercontent.com/images/PgzIMmQ18JgIV7buJlevm9mT8cE.jpg
layout: provider
modified: '2026-07-20'
name: Beacon Biosignals
nav: Providers
network: true
overview: 'Beacon Biosignals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Neurotechnology, EEG, and Brain Health.


  Beacon Biosignals'' developer surface includes documentation, engineering blog, support, changelog, and 19 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 12.1
      score: 13.2
      weight: 0.15
    base: 22.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.68
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 22.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beacon/beacon-2026-07-25T202700.png
security:
- kind: domain-security
  name: Beacon Biosignals Domain Security
  slug: beacon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beacon
tags:
- Company
- Healthcare
- Neurotechnology
- EEG
- Brain Health
- Sleep Medicine
- Clinical Trials
- Machine Learning
- Medical Devices
- Open Source
- Julia
website: https://beacon.bio/
---
