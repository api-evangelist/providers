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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/alterego/security/alterego-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alterego-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alterego.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alterego.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alterego.io/terms
- group: company
  title: ''
  type: Careers
  url: https://www.alterego.io/careers
- group: company
  title: ''
  type: PressKit
  url: https://docsend.com/view/s/dmda8mqzhcvqrkrk
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alteregoio/
- group: other
  title: ''
  type: X
  url: https://x.com/alterego_io
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/alterego_io/
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@alterego_io
- group: commercial
  href: https://artifacts.apis.io/alterego/terms/alterego-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alterego-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alterego/privacy/alterego-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alterego-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alterego/eligibility/alterego-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alterego-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alterego/ai-preferences/alterego-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alterego-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alterego/data-license/alterego-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alterego-data-license.yml
created: '2026-07-17'
description: 'Alterego is a Boston-based startup, spun out of the MIT Media Lab in 2025, building a near-telepathic silent-speech interface: a minimal, non-invasive wearable that detects the faint neuromuscular signals produced when a person internally verbalizes words, letting them interact with AI and computers without typing, tapping, or speaking aloud. Its "Silent Sense" technology responds only to intentional internal speech, keeping private thoughts private while enabling hands-free, screen-free messaging, queries, and information access. The company is pre-launch, backed by investors including Canaan, Granite Ventures, Mayfield, Rembrandt Venture Partners, and Cisco Investments. As of this profile Alterego publishes no public API or developer platform.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alterego.png
layout: provider
modified: '2026-07-17'
name: Alterego
nav: Providers
network: true
overview: Alterego is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Wearables, Silent Speech, and Human-Computer Interaction.
random_paper: 11
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.29
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.3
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
screenshot: https://apis.io/screenshots/alterego/alterego-2026-07-25T195820.png
security:
- kind: domain-security
  name: Alterego Domain Security
  slug: alterego-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alterego
tags:
- Company
- Artificial Intelligence
- Wearables
- Silent Speech
- Human-Computer Interaction
- Neural Interface
- Consumer Hardware
website: https://www.alterego.io/
---
