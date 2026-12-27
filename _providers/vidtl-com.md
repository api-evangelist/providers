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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for VidTL's AI video editing platform, as documented on the pricing page.
  name: VidTL API
  slug: vidtl-api
- baseURL: https://vidtl.com
  baseurl_source: declared
  description: VidTL API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: VidTL API
  slug: vidtl-com-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/vidtl-com/plans/vidtl-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vidtl-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vidtl-com/rules/vidtl-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vidtl-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vidtl-com/vocabulary/vidtl-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vidtl-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vidtl-com/conformance/vidtl-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vidtl-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/vidtl-com/hosts/vidtl-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vidtl-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vidtl-com/security/vidtl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidtl-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vidtl.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://vidtl.com/changelog/
- group: start
  title: ''
  type: Login
  url: https://vidtl.com/my-account/
- group: commercial
  title: ''
  type: Pricing
  url: https://vidtl.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vidtl.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://vidtl.com/app/video-editor
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vidtl.com/terms-conditions/
coverage:
  checked: '2026-11-28'
  detail: Provider's website is a JavaScript‑rendered SPA with no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://vidtl.com/pricing/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: VidTL provides an AI‑powered online video editor that lets users edit video by text commands, remove filler words, add captions, generate highlights, and apply motion graphics, all without watermarks. The platform offers a free tier with no installation required, targeting creators, marketers, and professionals who need fast, automated video production. It supports multi‑track timelines, AI‑assisted cuts, auto‑captioning, and a library of templates, delivering a cloud‑based editing experience accessible from any browser.
layout: provider
modified: '2026-11-28'
name: VidTL
nav: Providers
network: true
overview: 'VidTL is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Video Editing, Artificial Intelligence, Software-as-a-Service, and Free Tier.


  The VidTL catalog on APIs.io includes 1 Spectral governance ruleset.


  VidTL''s developer surface includes changelog, pricing, signup flow, and 10 more developer resources.'
plans:
- name: VidTL Plans Pricing
  plan_count: 3
  slug: vidtl-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: VidTL API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: vidtl-com-rules
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 24.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.19
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.8
    catalog_earned_first_party: 12.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 13.3
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VidTL Domain Security
  slug: vidtl-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vidtl-com
tags:
- Video Editing
- Artificial Intelligence
- Software-as-a-Service
- Free Tier
website: https://vidtl.com/
---
