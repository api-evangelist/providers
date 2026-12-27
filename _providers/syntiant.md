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
  href: https://artifacts.apis.io/syntiant/security/syntiant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syntiant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.syntiant.com/
- group: company
  title: ''
  type: About
  url: https://www.syntiant.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.syntiant.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/syntiant
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.syntiant.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.syntiant.com/terms-of-use
- group: company
  title: ''
  type: Investors
  url: https://www.syntiant.com/company/investors/
- group: company
  title: ''
  type: Careers
  url: https://www.syntiant.com/company/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/syntiant-corp
- group: agent
  href: https://artifacts.apis.io/syntiant/llms/syntiant-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syntiant-llms.txt
- group: commercial
  href: https://artifacts.apis.io/syntiant/terms/syntiant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/syntiant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/syntiant/privacy/syntiant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/syntiant-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/syntiant/eligibility/syntiant-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/syntiant-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/syntiant/ai-preferences/syntiant-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/syntiant-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/syntiant/data-license/syntiant-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/syntiant-data-license.yml
created: '2026-08-02'
description: Syntiant Corp is an Irvine, California edge-AI semiconductor company founded in 2017 that designs ultra-low-power Neural Decision Processors (NDPs) and the deep-learning models and tooling that run on them, bringing always-on speech, audio, sensor and vision inference to battery-powered devices without a cloud connection. Its silicon family spans the NDP100/NDP101, NDP102, NDP115, NDP120, NDP200 and NDP250, paired with a Training Development Kit (TDK) that maps TensorFlow models onto the NDP core and an embedded SDK for integration into customer firmware. In December 2024 Syntiant completed the USD 150 million acquisition of Knowles Corporation's Consumer MEMS Microphones business, taking the company from roughly 70 to nearly 1,700 employees and making microphones the majority of its revenue. Syntiant is a silicon, module and embedded-software supplier rather than an API provider - enrichment probing found no public web API, no OpenAPI or other machine-readable contract, no
  developer portal, no first-party package-registry SDKs and no event surface; its SDK and TDK are distributed to customers through a private GitLab and under agreement.
layout: provider
modified: '2026-08-02'
name: Syntiant
nav: Providers
network: true
overview: 'Syntiant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Edge AI, Artificial Intelligence, and Machine Learning.


  Syntiant''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.67
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 4.8
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/syntiant/syntiant-2026-09-02T161638.png
security:
- kind: domain-security
  name: Syntiant Domain Security
  slug: syntiant-domain-security
  summary_line: TLSv1.3 · DMARC
slug: syntiant
tags:
- Company
- Semiconductors
- Edge AI
- Artificial Intelligence
- Machine Learning
- TinyML
- Neural Processors
- Embedded Systems
- Sensors
- Microphones
- Consumer Electronics
- Hardware
website: https://www.syntiant.com/
---
