---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/aftershoot/plans/aftershoot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aftershoot-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/aftershoot/security/aftershoot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aftershoot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aftershoot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.aftershoot.com/en/
- group: operate
  title: ''
  type: Support
  url: https://aftershoot.com/support/
- group: company
  title: ''
  type: Blog
  url: https://aftershoot.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://aftershoot.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://account.aftershoot.com/auth?signup=true
- group: start
  title: ''
  type: Login
  url: https://account.aftershoot.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aftershoot.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aftershoot.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aftershootco
- group: operate
  title: ''
  type: Roadmap
  url: https://aftershoot.com/roadmap-2026/
- group: commercial
  href: https://artifacts.apis.io/aftershoot/terms/aftershoot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aftershoot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aftershoot/privacy/aftershoot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aftershoot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aftershoot/eligibility/aftershoot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aftershoot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aftershoot/ai-preferences/aftershoot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aftershoot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aftershoot/data-license/aftershoot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aftershoot-data-license.yml
created: '2026-07-17'
description: Aftershoot is a Techstars-backed company building desktop AI software for professional photographers that automates the post-shoot workflow. Its applications cull large photo sets by detecting duplicates, blinks, blur, and composition to pick the best frames, apply personalized AI editing that learns a photographer's style, and perform AI retouching, plus tools for building client galleries and selects. Aftershoot integrates with Adobe Lightroom Classic and Capture One and runs locally on macOS and Windows. There is no public web API, developer portal, or OpenAPI surface; the public code presence is internal Rust/Kotlin tooling on GitHub.
image: https://aftershoot.com/wp-content/uploads/2025/10/Meta-Image-about-us.webp
layout: provider
modified: '2026-07-17'
name: AfterShoot
nav: Providers
network: true
overview: 'AfterShoot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photography, Artificial Intelligence, Machine Learning, and Image Processing.


  AfterShoot''s developer surface includes documentation, support, engineering blog, pricing, signup flow, and 13 more developer resources.'
plans:
- name: AfterShoot Plans Pricing
  plan_count: 4
  slug: aftershoot-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    base: 23.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.7
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 22.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aftershoot/aftershoot-2026-07-25T181747.png
security:
- kind: domain-security
  name: AfterShoot Domain Security
  slug: aftershoot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aftershoot
tags:
- Company
- Photography
- Artificial Intelligence
- Machine Learning
- Image Processing
- Photo Culling
- Photo Editing
- Retouching
- Desktop Software
- Creative Tools
website: https://aftershoot.com/
---
