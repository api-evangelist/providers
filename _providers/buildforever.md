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
  href: https://artifacts.apis.io/buildforever/security/buildforever-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buildforever-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buildforever.com
- group: company
  title: ''
  type: Blog
  url: https://buildforever.com/engineering
- group: operate
  title: ''
  type: Support
  url: https://buildforever.com/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://extra.email/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://extra.email/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://extra.email/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://extra.email/why-extra
- group: agent
  href: https://artifacts.apis.io/buildforever/llms/buildforever-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buildforever-llms.txt
- group: commercial
  href: https://artifacts.apis.io/buildforever/terms/buildforever-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buildforever-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buildforever/privacy/buildforever-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buildforever-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/buildforever/eligibility/buildforever-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/buildforever-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/buildforever/ai-preferences/buildforever-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/buildforever-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/buildforever/data-license/buildforever-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/buildforever-data-license.yml
created: '2026-07-17'
description: BuildForever is a consumer software company building products that feel personal, magical, and deeply human. Its first product, Extra (extra.email), is a free AI email app for iPhone, Mac, and Gmail that automatically organizes the inbox into smart categories, summarizes what matters in a daily digest, cleans up subscriptions and unwanted senders, answers natural-language questions about your mail, and drafts replies in your own tone. Founded and led by CEO Naveen Gavini (formerly SVP/CPO at Pinterest), BuildForever is backed by Abstract Ventures, Felicis, and DST Global, with angel investors including Ben Silbermann, Guillermo Rauch, and Paul Buchheit. The company does not currently publish a public developer API; this profile captures its consumer product surface and identity.
image: https://buildforever.com/logo.svg
layout: provider
modified: '2026-07-18'
name: Buildforever
nav: Providers
network: true
overview: 'Buildforever is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Email, Consumer, and Productivity.


  Buildforever''s developer surface includes engineering blog, support, changelog, getting-started guide, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 17.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.58
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/buildforever/buildforever-2026-07-25T204045.png
security:
- kind: domain-security
  name: Buildforever Domain Security
  slug: buildforever-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: buildforever
tags:
- Company
- Artificial Intelligence
- Email
- Consumer
- Productivity
- Gmail
- iOS
website: https://buildforever.com
---
