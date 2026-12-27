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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://strawberrybrowser.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://strawberrybrowser.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.strawberrybrowser.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://strawberrybrowser.com/tutorials
- group: company
  title: ''
  type: Blog
  url: https://strawberrybrowser.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://strawberrybrowser.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://strawberrybrowser.com/join-discord
- group: commercial
  title: ''
  type: TermsOfService
  url: https://strawberrybrowser.com/legal/business-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://strawberrybrowser.com/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://strawberrybrowser.com/security
- group: auth
  href: https://artifacts.apis.io/strawberry/security/strawberry-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/strawberry-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/strawberry/well-known/strawberry-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/strawberry-security.txt
- group: agent
  href: https://artifacts.apis.io/strawberry/well-known/strawberry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strawberry-well-known.yml
- group: auth
  href: https://artifacts.apis.io/strawberry/security/strawberry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strawberry-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/strawberry/llms/strawberry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strawberry-llms.txt
created: '2026-07-17'
description: 'Strawberry is an agentic web browser for macOS with AI companions that work inside it: you describe an outcome and a companion operates the open web on your behalf — logged in as you, across many tabs — to research, extract data, fill forms, draft messages, and run multi-step work end to end ("Do hours of work in minutes"). Companions are persistent AI teammates you brief once; Routines run work on a schedule; Skills save a workflow to re-run in one line; Integrations let companions act across apps you are already signed into (Gmail, Google Sheets, Notion, Slack, Stripe, and more). It keeps a human in control, asking approval before consequential actions. Distributed as a desktop app, metered in credits. Backed by EQT Ventures and General Catalyst. Strawberry publishes no public REST/OpenAPI developer API as of this profiling; its surface is the consumer app plus web documentation, a security program, and machine-readable llms.txt and security.txt.'
image: https://strawberrybrowser.com/images/og-image.png
layout: provider
modified: '2026-10-06'
name: Strawberry
nav: Providers
network: true
overview: 'Strawberry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agentic Browser, AI Agents, and Browser.


  Strawberry''s developer surface includes documentation, getting-started guide, engineering blog, pricing, support, and 10 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 17.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 18.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/strawberry/strawberry-2026-09-02T161000.png
security:
- kind: domain-security
  name: Strawberry Domain Security
  slug: strawberry-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Strawberry Vulnerability Disclosure
  slug: strawberry-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: strawberry
tags:
- Company
- Artificial Intelligence
- Agentic Browser
- AI Agents
- Browser
- Productivity
- Automation
- Web Scraping
website: https://strawberrybrowser.com/
---
