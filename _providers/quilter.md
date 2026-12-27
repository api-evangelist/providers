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
  href: https://artifacts.apis.io/quilter/security/quilter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quilter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quilter.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.quilter.ai/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.quilter.ai/en/
- group: operate
  title: ''
  type: Support
  url: https://www.quilter.ai/support
- group: operate
  title: ''
  type: Community
  url: https://community.quilter.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.quilter.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.quilter.ai/changelog
- group: operate
  href: https://artifacts.apis.io/quilter/changelog/quilter-changelog.yml
  title: Quilter Changelog (harvested)
  type: ChangeLog
  url: changelog/quilter-changelog.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quilter.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.quilter.ai/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quilter.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quilter.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/quilter/terms/quilter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quilter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quilter/privacy/quilter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quilter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quilter/eligibility/quilter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quilter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/quilter/ai-preferences/quilter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/quilter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/quilter/data-license/quilter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quilter-data-license.yml
created: '2026-07-17'
description: Quilter is a physics-driven AI platform that automates printed circuit board (PCB) placement and routing. Using reinforcement learning, it converts a schematic into multiple fabrication-ready layout candidates in hours instead of weeks, validating each against physical constraints through Physics Rule Checks (impedance control, differential pairs, power nets, bypass capacitors, keepouts, and stackup rules). Quilter supports Altium, Cadence Allegro, Siemens Xpedition, KiCAD, and OrCAD formats and handles boards of roughly 100-1,000 components with 2,000-5,000 pins to route. It is delivered as a hosted web application (app.quilter.ai) with a startup program and a free tier; there is no public developer API, SDK, or CLI surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quilter.png
layout: provider
modified: '2026-07-20'
name: Quilter
nav: Providers
network: true
overview: 'Quilter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, PCB Design, EDA, and Electronics Design Automation.


  Quilter''s developer surface includes documentation, support, engineering blog, changelog, pricing, and 13 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 20.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.96
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 20.0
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
screenshot: https://apis.io/screenshots/quilter/quilter-2026-09-02T152655.png
security:
- kind: domain-security
  name: Quilter Domain Security
  slug: quilter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quilter
tags:
- Company
- Artificial Intelligence
- PCB Design
- EDA
- Electronics Design Automation
- Reinforcement Learning
- Hardware
- Automation
website: https://www.quilter.ai
---
