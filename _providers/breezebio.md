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
- group: company
  title: ''
  type: Careers
  url: https://breezebio.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/breezebio
- group: agent
  href: https://artifacts.apis.io/breezebio/llms/breezebio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/breezebio-llms.txt
- group: auth
  href: https://artifacts.apis.io/breezebio/security/breezebio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/breezebio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://breezebio.com/
- group: company
  title: ''
  type: Blog
  url: https://breezebio.com/news/
- group: operate
  title: ''
  type: Support
  url: https://breezebio.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://breezebio.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://breezebio.com/legal/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/breezebio/terms/breezebio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/breezebio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/breezebio/privacy/breezebio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/breezebio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/breezebio/eligibility/breezebio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/breezebio-eligibility.yml
created: '2026-07-17'
description: BreezeBio (formerly GenEdit) is a South San Francisco genetic-medicine company developing precision-delivered nucleic acid therapies for autoimmune disease and oncology. Its proprietary NanoGalaxy platform uses non-lipid, hydrophilic polymer nanoparticles of tunable size, charge, and composition to selectively deliver DNA, RNA, and ribonucleoprotein payloads to specific tissues and cell types beyond the liver — including immune cells and targets in the heart, lung, and central nervous system. The company is advancing an internal therapeutic pipeline led by BRZ-101, which aims to restore immune tolerance in type 1 diabetes, and in February 2026 closed a $60M Series B backed by DCVC Bio, Sequoia Capital, and other investors. BreezeBio is a research-stage biopharmaceutical company and does not currently publish a public developer API, SDKs, or API documentation; this profile tracks its corporate and identity surface within the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/breezebio.png
layout: provider
modified: '2026-07-18'
name: Breezebio
nav: Providers
network: true
overview: 'Breezebio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Genetic Medicine, Drug Delivery, and Therapeutics.


  Breezebio''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/breezebio/breezebio-2026-07-25T203747.png
security:
- kind: domain-security
  name: Breezebio Domain Security
  slug: breezebio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: breezebio
tags:
- Company
- Biotechnology
- Genetic Medicine
- Drug Delivery
- Therapeutics
- Life Sciences
- Nanoparticles
- Healthcare
website: https://breezebio.com/
---
