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
- group: commercial
  href: https://artifacts.apis.io/uizard-technologies/plans/uizard-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uizard-technologies-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/uizard-technologies/security/uizard-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uizard-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uizard.io/
- group: company
  title: ''
  type: About
  url: https://uizard.io/about
- group: company
  title: ''
  type: Blog
  url: https://uizard.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://uizard.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.uizard.io/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.uizard.io/auth/login
- group: operate
  title: ''
  type: Support
  url: https://support.uizard.io/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uizard.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uizard.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uizard-technologies
- group: operate
  href: https://artifacts.apis.io/uizard-technologies/changelog/uizard-technologies-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/uizard-technologies-changelog.yml
- group: build
  href: https://artifacts.apis.io/uizard-technologies/packages/uizard-technologies-packages.yml
  title: ''
  type: Packages
  url: packages/uizard-technologies-packages.yml
- group: agent
  href: https://artifacts.apis.io/uizard-technologies/llms/uizard-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uizard-technologies-llms.txt
- group: other
  href: https://artifacts.apis.io/uizard-technologies/privacy/uizard-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uizard-technologies-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/uizard-technologies/terms/uizard-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uizard-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uizard-technologies/eligibility/uizard-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uizard-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/uizard-technologies/ai-preferences/uizard-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/uizard-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/uizard-technologies/data-license/uizard-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/uizard-technologies-data-license.yml
created: '2026-07-17'
description: Uizard is an AI-powered UI design and prototyping platform that lets non-designers turn text prompts, screenshots, and hand-drawn sketches into editable mockups and multi-screen prototypes. Founded in Copenhagen out of the pix2code machine-learning research project, Uizard ships AI features including Autodesigner 2.0, Design Assistant, Screenshot Scanner, Wireframe Scanner, and Design Review, and joined Miro in May 2024 while continuing to operate as its own product. It was surfaced as a portfolio company of insight-partners. Uizard publishes no public developer portal, API documentation, or client SDKs, so this profile captures the company's real public web, legal, support, release-notes, and security surface plus its GitHub organization and first-party open-source tooling.
image: https://uizard.io/opengraph-2021-04-26-10-35.png
layout: provider
modified: '2026-07-21'
name: Uizard Technologies
nav: Providers
network: true
overview: 'Uizard Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design, Artificial Intelligence, Prototyping, and Wireframing.


  Uizard Technologies'' developer surface includes engineering blog, pricing, signup flow, support, changelog, and 15 more developer resources.'
plans:
- name: Uizard Technologies Plans Pricing
  plan_count: 4
  slug: uizard-technologies-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 22.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.0
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 22.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uizard-technologies/uizard-technologies-2026-09-02T164742.png
security:
- kind: domain-security
  name: Uizard Technologies Domain Security
  slug: uizard-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uizard-technologies
tags:
- Company
- Design
- Artificial Intelligence
- Prototyping
- Wireframing
- UI Design
- Software-as-a-Service
website: https://uizard.io/
---
