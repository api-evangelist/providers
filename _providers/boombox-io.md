---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/boombox-io/plans/boombox-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boombox-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/boombox-io/llms/boombox-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boombox-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/boombox-io/well-known/boombox-io-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/boombox-io-help-security.txt
- group: agent
  href: https://artifacts.apis.io/boombox-io/well-known/boombox-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boombox-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/boombox-io/hosts/boombox-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boombox-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/boombox-io/vendors/boombox-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boombox-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.boombox.io/en/articles/6584477-getting-started-with-boombox-io
- group: auth
  href: https://artifacts.apis.io/boombox-io/security/boombox-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boombox-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boombox.io
- group: docs
  title: ''
  type: Documentation
  url: https://boombox.io/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://boombox.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://boombox.io/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boombox.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boombox.io/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://help.boombox.io/
- group: start
  title: ''
  type: Login
  url: https://app.boombox.io/login?
- group: commercial
  href: https://artifacts.apis.io/boombox-io/terms/boombox-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boombox-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boombox-io/privacy/boombox-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boombox-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boombox-io/eligibility/boombox-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boombox-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boombox-io/ai-preferences/boombox-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boombox-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/boombox-io/data-license/boombox-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boombox-io-data-license.yml
coverage:
  checked: '2026-10-02'
  detail: No public API contract or developer documentation was found despite probing known hosts and documentation pages.
  evidence:
  - status: 200
    url: https://boombox.io/pricing/
  reason: no-developer-program
  state: none
created: '2026-10-02'
description: Boombox.io is an all‑in‑one platform for musicians, offering tools for distribution, AI‑powered mastering, stem splitting, lyric generation, and chord progression creation. It provides apps for macOS, iOS, and Android, along with a web portal for managing releases, collaborations, and monetization. The service aims to simplify music production and distribution for independent artists and producers.
image: https://boombox.io/wp-content/uploads/2025/01/boombox-tagline.jpg
layout: provider
modified: '2026-10-02'
name: boombox.io
nav: Providers
network: true
overview: 'boombox.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Distribution, AI Tools, and Platform.


  boombox.io''s developer surface includes getting-started guide, documentation, pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: boombox.io Plans Pricing
  plan_count: 4
  slug: boombox-io-plans-pricing
random_paper: 19
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 26.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.44
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 26.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boombox-io/boombox-io-2026-11-03T122232.png
security:
- kind: domain-security
  name: boombox.io Domain Security
  slug: boombox-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: boombox-io
tags:
- Company
- Music
- Distribution
- AI Tools
- Platform
website: https://boombox.io
---
