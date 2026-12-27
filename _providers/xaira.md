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
  href: https://artifacts.apis.io/xaira/security/xaira-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xaira-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/xaira/well-known/xaira-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xaira-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.xaira.com/
- group: company
  title: ''
  type: Blog
  url: https://www.xaira.com/news-content
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xaira.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xaira.com/terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Xaira-Therapeutics
- group: operate
  title: ''
  type: Support
  url: mailto:info@xaira.com
- group: commercial
  href: https://artifacts.apis.io/xaira/terms/xaira-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xaira-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xaira/privacy/xaira-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xaira-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xaira/eligibility/xaira-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xaira-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/xaira/ai-preferences/xaira-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/xaira-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/xaira/data-license/xaira-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xaira-data-license.yml
created: '2026-07-17'
description: Xaira Therapeutics is a South San Francisco-based biotechnology company building the transformative artificial intelligence that discovers and develops the next generation of medicines. Founded in 2023 and launched publicly in 2024 out of ARCH Venture Partners and Foresight Labs, Xaira couples large-scale generative and predictive AI models with in-house wet-lab data generation to design novel therapeutics, shorten development timelines, and lower the cost of bringing medicines to patients. The company's research spans protein design, molecular machine learning, and genome-scale perturbation modeling (its open X-Cell diffusion language model). Xaira does not currently operate a public developer platform, API, or SDK; this API Evangelist profile tracks its public web, security, and open-source research surface.
image: https://www.xaira.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Xaira
nav: Providers
network: true
overview: 'Xaira is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Artificial Intelligence, Drug Discovery, and Machine Learning.


  Xaira''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.64
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.6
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
screenshot: https://apis.io/screenshots/xaira/xaira-2026-09-02T171053.png
security:
- kind: domain-security
  name: Xaira Domain Security
  slug: xaira-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xaira
tags:
- Company
- Biotechnology
- Artificial Intelligence
- Drug Discovery
- Machine Learning
- Protein Design
- Life Sciences
- Therapeutics
website: https://www.xaira.com/
---
