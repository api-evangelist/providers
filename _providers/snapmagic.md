---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
api_count: 1
apis:
- description: HTTP API that gives programmatic access to SnapMagic Search's library of electronic component symbols, PCB footprints, and 3D models. Access is provided on request via the get-api page.
  name: SnapMagic Search API
  slug: snapmagic-search-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/snapmagic/plans/snapmagic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snapmagic-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/snapmagic/security/snapmagic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snapmagic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.snapmagic.com/
- group: start
  title: ''
  type: Portal
  url: https://www.snapeda.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.snapeda.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.snapeda.com/get-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.snapeda.com/about/import/
- group: operate
  title: ''
  type: Support
  url: https://support.snapmagic.com/en/
- group: company
  title: ''
  type: Blog
  url: https://blog.snapeda.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/snapeda
- group: commercial
  title: ''
  type: Pricing
  url: https://www.snapeda.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.snapeda.com/account/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.snapeda.com/about/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.snapeda.com/about/privacy/
- group: commercial
  href: https://artifacts.apis.io/snapmagic/terms/snapmagic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/snapmagic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/snapmagic/privacy/snapmagic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/snapmagic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/snapmagic/eligibility/snapmagic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/snapmagic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/snapmagic/ai-preferences/snapmagic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/snapmagic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/snapmagic/data-license/snapmagic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/snapmagic-data-license.yml
created: '2026-07-17'
description: SnapMagic (formerly SnapEDA) is a Silicon Valley company building an AI operating system for electronics design, used by more than two million hardware engineers worldwide. Its SnapMagic Search product provides free, ready-to-use PCB footprints, schematic symbols, and 3D models for millions of electronic components, complete with datasheets and real-time pricing, plus plugins for Altium, KiCad, Eagle, Cadence, Fusion 360, and other CAD tools. SnapMagic also offers an AI copilot for circuit design (circuit auto-completion, natural-language schematic interaction, and bill-of-materials optimization) and an HTTP API that gives programmatic access to its symbol and footprint library. The company is backed by Y Combinator and serves component suppliers through syndication, analytics, and viewer tools.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/snapmagic.png
layout: provider
modified: '2026-07-21'
name: SnapMagic
nav: Providers
network: true
overview: 'SnapMagic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electronics, PCB Design, Electronic Design Automation, and CAD.


  SnapMagic''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: SnapMagic Plans Pricing
  plan_count: 5
  slug: snapmagic-plans-pricing
random_paper: 27
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 31.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.63
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 30.6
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
screenshot: https://apis.io/screenshots/snapmagic/snapmagic-2026-09-02T160005.png
security:
- kind: domain-security
  name: SnapMagic Domain Security
  slug: snapmagic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: snapmagic
tags:
- Company
- Electronics
- PCB Design
- Electronic Design Automation
- CAD
- Components
- Symbols
- Footprints
- Hardware
- Semiconductors
- Artificial Intelligence
- Search
website: https://www.snapmagic.com/
---
