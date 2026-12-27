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
  href: https://artifacts.apis.io/pops/security/pops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pops-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pops.fyi
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pops.fyi/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pops.fyi/privacy
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/Y5GsdRPFKT
- group: operate
  title: ''
  type: HelpCenter
  url: https://pops.fyi/faq
- group: commercial
  href: https://artifacts.apis.io/pops/terms/pops-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pops-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pops/privacy/pops-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pops-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pops/eligibility/pops-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pops-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pops/ai-preferences/pops-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pops-ai-preferences.yml
created: '2026-07-17'
description: Pops is a consumer mobile application, built by Undefined Software, Inc. and backed by Y Combinator (Spring 2026), that lets users create, remix, and share AI-powered mini games with friends. Every play instantly becomes a funny gameplay/reaction video you can send to friends. Pops is available on iOS and Android and is organized around game categories such as arcade, 3D, racing, sports, puzzles, party, and reaction games. It is an end-user social and gaming product with no public API, SDK, or developer platform at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pops.png
layout: provider
modified: '2026-07-20'
name: Pops
nav: Providers
network: true
overview: 'Pops is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Gaming, Social, and Artificial Intelligence.


  Pops'' developer surface includes support and 9 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.21
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.2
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
screenshot: https://apis.io/screenshots/pops/pops-2026-09-02T151756.png
security:
- kind: domain-security
  name: Pops Domain Security
  slug: pops-domain-security
  summary_line: TLSv1.3
slug: pops
tags:
- Company
- Consumer
- Gaming
- Social
- Artificial Intelligence
- Mobile
- Entertainment
website: https://pops.fyi
---
