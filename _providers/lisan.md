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
  href: https://artifacts.apis.io/lisan/plans/lisan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lisan-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://lisan.com/company/news/
- group: company
  title: ''
  type: Website
  url: https://lisan.ai
- group: start
  title: Lisan web application
  type: Login
  url: https://app.lisan.com
- group: commercial
  title: Pricing for individuals
  type: Pricing
  url: https://www.lisan.ai/pricing
- group: commercial
  title: Pricing for institutions
  type: Pricing
  url: https://www.lisan.ai/institutional-pricing
- group: operate
  title: Contact
  type: Support
  url: https://www.lisan.ai/contact
- group: operate
  title: Institutional contact (channel for API and SDK access)
  type: Support
  url: https://www.lisan.ai/institutional-contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lisan.ai/terms
- group: commercial
  title: Chrome extension privacy policy (the only privacy policy Lisan publishes)
  type: PrivacyPolicy
  url: https://www.lisan.ai/lisan-chrome-extension-privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/lisan_ar
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lisanai/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/LisanArabic
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/lisan.ai/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCmkmpvtag3bk7XrwpInsFiw
- group: auth
  href: https://artifacts.apis.io/lisan/security/lisan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lisan-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lisan/llms/lisan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lisan-llms.txt
created: '2026-07-17'
description: Lisan is an AI-powered Arabic proofreading and writing-assistance platform, headquartered in the UAE and backed by 500 Global. Its language engine detects and corrects eight classes of error in Arabic text — spelling, grammar, morphology, semantics, style, formatting, proper nouns, and citations — and returns context-aware suggestions together with explanations that help writers build language skill, plus error statistics and performance reporting. Lisan reaches writers through a web application, a Windows desktop app, Microsoft Word, PowerPoint and Outlook add-ins, Chrome and Edge browser extensions, and a WordPress plugin. For institutions it adds enforcement of an organization's own style guide, writing-productivity tooling, and analytics dashboards, and it advertises an API and SDK for developers. As of July 2026 that developer surface is not publicly documented — Lisan publishes no developer portal, API reference, base URL, or machine-readable specification, and API/SDK
  access is arranged through its institutional contact channel.
image: https://cdn.prod.website-files.com/660d253c41a3be6dd1617c5c/67d16d2c0c7a550024149cdf_logo%20black%20256%201.png
layout: provider
modified: '2026-10-06'
name: Lisan
nav: Providers
network: true
overview: 'Lisan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Arabic, Artificial Intelligence, Natural Language Processing, and Proofreading.


  Lisan''s developer surface includes engineering blog, pricing, support, YouTube channel, and 13 more developer resources.'
plans:
- name: Lisan Plans Pricing
  plan_count: 3
  slug: lisan-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 17.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.99
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lisan/lisan-2026-07-25T225320.png
security:
- kind: domain-security
  name: Lisan Domain Security
  slug: lisan-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lisan
tags:
- Company
- Arabic
- Artificial Intelligence
- Natural Language Processing
- Proofreading
- Writing
- Grammar
- Language Learning
- Productivity
- Content
website: https://lisan.ai
---
