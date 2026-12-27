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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://suzy.com
- group: company
  title: ''
  type: Blog
  url: https://www.suzy.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.suzy.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.suzy.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.suzy.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/suzy/llms/suzy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/suzy-llms.txt
- group: auth
  href: https://artifacts.apis.io/suzy/security/suzy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/suzy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/suzy/security/suzy-trust-center.yml
  title: ''
  type: Compliance
  url: security/suzy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/suzy/security/suzy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suzy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/suzy/terms/suzy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/suzy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/suzy/privacy/suzy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/suzy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/suzy/compliance/suzy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/suzy-compliance.yml
- group: other
  href: https://artifacts.apis.io/suzy/eligibility/suzy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/suzy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/suzy/ai-preferences/suzy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/suzy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/suzy/data-license/suzy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/suzy-data-license.yml
created: '2026-07-17'
description: Suzy is an AI-driven consumer insights platform that unifies quantitative surveys (Suzy Insights), qualitative research (moderated Suzy Live IDIs and AI-moderated Suzy Speaks voice interviews), real-time cultural trend intelligence (Suzy Signals), and on-demand access to 1M+ verified consumers protected by BIOTIC fraud detection (Suzy Audiences). Its AI Suite adds screeners, summaries, themeing, and predictive heatmaps so enterprise brand, product, marketing, shopper, and insights teams can validate ideas and move at the speed of culture. Surfaced as a foundry-group portfolio company and enriched from public web sources; Suzy publishes no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/suzy.png
layout: provider
modified: '2026-07-21'
name: Suzy
nav: Providers
network: true
overview: 'Suzy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Consumer Insights, Market Research, and Surveys.


  Suzy''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.75
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/suzy/suzy-2026-09-02T161329.png
security:
- kind: domain-security
  name: Suzy Domain Security
  slug: suzy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Suzy Trust Center
  slug: suzy-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, ISO 27701, ISO 42001, ESOMAR
slug: suzy
tags:
- Company
- Software-as-a-Service
- Consumer Insights
- Market Research
- Surveys
- Audiences
- Artificial Intelligence
website: https://suzy.com
---
