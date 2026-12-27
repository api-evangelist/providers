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
- group: company
  title: ''
  type: Website
  url: https://getballoon.com
- group: commercial
  title: ''
  type: Pricing
  url: https://getballoon.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getballoon.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getballoon.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://balloon.app/login
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.balloon.app/
- group: company
  title: ''
  type: Blog
  url: https://blog.getballoon.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.getballoon.com/rss.xml
- group: agent
  href: https://artifacts.apis.io/balloon/llms/balloon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/balloon-llms.txt
- group: auth
  href: https://artifacts.apis.io/balloon/security/balloon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/balloon-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/balloon/terms/balloon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/balloon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/balloon/privacy/balloon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/balloon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/balloon/eligibility/balloon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/balloon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/balloon/ai-preferences/balloon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/balloon-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/balloon/data-license/balloon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/balloon-data-license.yml
created: '2026-07-17'
description: Balloon is a research-backed team collaboration and decision-making platform built to eliminate groupthink and give quieter voices a psychologically safe way to contribute. Its core workflow, called a "flight," is a two-stage, partly anonymous process in which a leader poses a question, team members submit ideas ("balloons") and discuss them, and the group then evaluates and "pumps" the strongest ideas on merit, surfacing a Balloon Score that shows consensus and buy-in. Balloon ships 150+ expert-authored flight templates across 25 business areas and supports asynchronous, time-zone-independent participation, positioning itself as a replacement for status and ideation meetings (the company cites a 70% reduction in meeting time and that ~80% of information shared is new to the organization). Founded by Amanda Greenberg and Noah Bornstein, Balloon is backed by 500 Global and other investors, with an advisory board including Adam Grant, Amy Edmondson, and Daniel Pink. It is a SaaS
  web application (app at balloon.app) with no public developer API, OpenAPI, or developer portal at this time.
image: https://getballoon.com/images/og-logo.png
layout: provider
modified: '2026-07-18'
name: Balloon
nav: Providers
network: true
overview: 'Balloon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collaboration, Team Collaboration, Decision-Making, and Employee Engagement.


  Balloon''s developer surface includes pricing, engineering blog, and 13 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.47
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/balloon/balloon-2026-07-25T202312.png
security:
- kind: domain-security
  name: Balloon Domain Security
  slug: balloon-domain-security
  summary_line: TLSv1.3
slug: balloon
tags:
- Company
- Collaboration
- Team Collaboration
- Decision-Making
- Employee Engagement
- Meetings
- Productivity
- Anonymous Feedback
website: https://getballoon.com
---
