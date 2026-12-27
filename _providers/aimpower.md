---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Automated, programmatic access to the same AI creative-evaluation engine behind the Brainsuite application. Partners and enterprise customers upload assets (or supply asset URLs), declare attributes s
  name: Brainsuite Creative Effectiveness API
  slug: aimpower-creative-effectiveness-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/aimpower/plans/aimpower-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aimpower-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aimpower/rate-limits/aimpower-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aimpower-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://brainsuite.ai/feed/
- group: auth
  href: https://artifacts.apis.io/aimpower/security/aimpower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimpower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brainsuite.ai/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://brainsuite.ai/en/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://brainsuite.ai/en/demo/
- group: start
  title: ''
  type: Login
  url: https://app.brainsuite.ai/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brainsuite.ai/en/data-protection/
- group: operate
  title: ''
  type: Support
  url: https://brainsuite.ai/en/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://brainsuite.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://brainsuite.ai/en/resources/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.brainsuite.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brainsuite-gmbh/
- group: operate
  href: https://artifacts.apis.io/aimpower/changelog/aimpower-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aimpower-changelog.yml
- group: design
  href: https://artifacts.apis.io/aimpower/lifecycle/aimpower-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aimpower-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aimpower/conformance/aimpower-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aimpower-conformance.yml
- group: build
  href: https://artifacts.apis.io/aimpower/packages/aimpower-packages.yml
  title: ''
  type: Packages
  url: packages/aimpower-packages.yml
- group: agent
  href: https://artifacts.apis.io/aimpower/llms/aimpower-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aimpower-llms.txt
- group: other
  href: https://artifacts.apis.io/aimpower/compliance/aimpower-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aimpower-compliance.yml
created: '2026-09-14'
description: Brainsuite.ai GmbH - founded in 2020 in Hamburg as aimpower GmbH, now registered at Kuddewoerde, Germany - builds Brainsuite, an AI creative-effectiveness platform that predicts how an advertising asset will perform before any media budget is committed. Built on applied consumer-neuroscience models, it scores video, static, packaging, shelf, out-of-home, digital-banner and social-media creative against an ACE (Advertising Creative Effectiveness) score with pillars for attention, persuasion, strategic fit, processing ease, emotional engagement and branding. Alongside the self-serve app at app.brainsuite.ai, it sells a Creative Effectiveness API that partner platforms - generative-AI tools, creative production suites, ad-tech, DAM systems and creator networks - embed to score every asset in-workflow. The API is marketed publicly but its reference and credentials are issued only through a sales conversation.
image: https://brainsuite.ai/wp-content/uploads/2025/09/brainsuite_logo-1.webp
layout: provider
modified: '2026-10-06'
name: Brainsuite.ai
nav: Providers
network: true
overview: 'Brainsuite.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Marketing, Artificial Intelligence, and Creative Effectiveness.


  Brainsuite.ai''s developer surface includes pricing, signup flow, support, engineering blog, changelog, and 15 more developer resources.'
plans:
- name: Brainsuite.ai Plans Pricing
  plan_count: 4
  slug: aimpower-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Brainsuite.ai Rate Limits
  slug: aimpower-rate-limits
scopes:
- name: Brainsuite.ai Scopes
  scope_count: 4
  slug: aimpower-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 27.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.99
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 29.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aimpower/aimpower-2026-10-11T093322.png
security:
- kind: authentication
  name: Brainsuite.ai Authentication
  slug: aimpower-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Brainsuite.ai Domain Security
  slug: aimpower-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Brainsuite.ai Trust Center
  slug: aimpower-trust-center
  summary_line: trust center published
slug: aimpower
tags:
- Company
- Advertising
- Marketing
- Artificial Intelligence
- Creative Effectiveness
- Ad Testing
- Market Research
- Consumer Neuroscience
- Media
- Software-as-a-Service
- Germany
website: https://brainsuite.ai/en/
---
