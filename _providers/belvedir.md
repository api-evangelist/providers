---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/belvedir/security/belvedir-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/belvedir-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://belvedir.ai/
- group: company
  title: ''
  type: Blog
  url: https://belvedir.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://belvedir.ai/releases
- group: operate
  href: https://artifacts.apis.io/belvedir/changelog/belvedir-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/belvedir-changelog.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://belvedir.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://belvedir.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fractal-machine-research/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/fractalml
- group: auth
  href: https://artifacts.apis.io/belvedir/security/belvedir-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/belvedir-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/belvedir/terms/belvedir-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/belvedir-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/belvedir/privacy/belvedir-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/belvedir-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/belvedir/eligibility/belvedir-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/belvedir-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/belvedir/ai-preferences/belvedir-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/belvedir-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/belvedir/data-license/belvedir-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/belvedir-data-license.yml
created: '2026-07-17'
description: 'Belvedir is an autonomous private AI platform built by Fractal Machine Research, Inc. (a Y Combinator Summer 2026 company). It lets individuals and teams train custom AI models and memory systems, host them privately on single-tenant infrastructure, and continually improve them through use: it collects agent calls and production traces, converts those traces into training data, and fine-tunes models with reinforcement learning in a continuous loop before redeploying on private infrastructure. The stated aim is to let everyday individuals own their own artificial intelligence rather than rent it from a shared provider. The product is in closed alpha and access is currently granted by request; there is no public API or developer documentation yet, so this profile captures the company''s public identity and will be enriched as a developer surface appears.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/belvedir.png
layout: provider
modified: '2026-07-18'
name: Belvedir
nav: Providers
network: true
overview: 'Belvedir is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Reinforcement Learning, and Private AI.


  Belvedir''s developer surface includes engineering blog, changelog, and 13 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.75
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/belvedir/belvedir-2026-07-25T202717.png
security:
- kind: domain-security
  name: Belvedir Domain Security
  slug: belvedir-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: belvedir
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Reinforcement Learning
- Private AI
- Fine-Tuning
- LLM
- Agents
- Model Hosting
website: https://belvedir.ai/
---
