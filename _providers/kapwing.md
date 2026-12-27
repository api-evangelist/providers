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
    agent_skills: partial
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/kapwing/plans/kapwing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kapwing-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.kapwing.com/blog/rss/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/kapwing/plugin-helpers/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/kapwing/plugin-helpers/releases
- group: company
  title: ''
  type: Website
  url: https://www.kapwing.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kapwing.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.kapwing.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.kapwing.com/help/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kapwing.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kapwing.com/policies/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kapwing
- group: build
  href: https://artifacts.apis.io/kapwing/packages/kapwing-packages.yml
  title: ''
  type: Packages
  url: packages/kapwing-packages.yml
- group: build
  href: https://artifacts.apis.io/kapwing/packages/kapwing-packages.yml
  title: ''
  type: SDKs
  url: packages/kapwing-packages.yml
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/kapwing/plugin-helpers
- group: agent
  href: https://artifacts.apis.io/kapwing/llms/kapwing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kapwing-llms.txt
- group: auth
  href: https://artifacts.apis.io/kapwing/security/kapwing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kapwing-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kapwing/terms/kapwing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kapwing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kapwing/privacy/kapwing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kapwing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kapwing/eligibility/kapwing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kapwing-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kapwing/ai-preferences/kapwing-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kapwing-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kapwing/data-license/kapwing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kapwing-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kapwing/codex-sdk
created: '2026-07-17'
description: Kapwing is a browser-based, AI-powered video creation platform used by more than 30 million creators and creative teams to generate, edit, caption, translate, dub, and repurpose video from a single prompt. Core tools include a drag-and-drop video and audio editor, subtitle and transcription generation, text-to-speech and dubbing in 40+ languages, a prompt-to-video generator, smart cut and clean audio, B-roll generation, and a repurpose studio for turning long videos into social clips. Kapwing (San Francisco, CA) is backed by CRV. It does not publish a public REST API; its developer surface is the official Kapwing Plugin API (the @kapwing/plugin-helpers npm package), which lets whitelisted plugins add media to the Kapwing editor canvas.
image: https://cdn-useast1.kapwing.com/static/mbw-o_OcLDGS-image.webp
layout: provider
modified: '2026-10-06'
name: Kapwing
nav: Providers
network: true
overview: 'Kapwing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Video, Video Editing, and Content Creation.


  Kapwing''s developer surface includes pricing, engineering blog, support, and 19 more developer resources.'
plans:
- name: Kapwing Plans Pricing
  plan_count: 4
  slug: kapwing-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 25.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.64
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 20.2
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 24.6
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
screenshot: https://apis.io/screenshots/kapwing/kapwing-2026-07-25T223515.png
security:
- kind: domain-security
  name: Kapwing Domain Security
  slug: kapwing-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kapwing
tags:
- Company
- Media
- Video
- Video Editing
- Content Creation
- Artificial Intelligence
- Plugins
- Software-as-a-Service
website: https://www.kapwing.com/
---
