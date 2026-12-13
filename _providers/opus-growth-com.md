---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: API for Opus Growth platform, documented at the developer portal.
  name: Opus Growth API
  slug: opus-growth-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/opus-growth-com/plans/opus-growth-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opus-growth-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/opus-growth-com/security/opus-growth-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/opus-growth-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/opus-growth-com/llms/opus-growth-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opus-growth-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/opus-growth-com/well-known/opus-growth-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opus-growth-com-security.txt
- group: auth
  href: https://artifacts.apis.io/opus-growth-com/well-known/opus-growth-com-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opus-growth-com-platform-security.txt
- group: agent
  href: https://artifacts.apis.io/opus-growth-com/well-known/opus-growth-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opus-growth-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/opus-growth-com/hosts/opus-growth-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opus-growth-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/opus-growth-com/vendors/opus-growth-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opus-growth-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opus-growth.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opus-growth.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://opus-growth.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://platform.opus-growth.com/docs
- group: company
  title: ''
  type: Blog
  url: https://opus-growth.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://opus-growth.com/blog/how-to-connect-google-ads-to-claude-or-chatgpt/
- group: auth
  href: https://artifacts.apis.io/opus-growth-com/security/opus-growth-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opus-growth-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opus-growth-com/security/opus-growth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opus-growth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opus-growth.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://opus-growth.com/mcp
  - status: 401
    url: https://platform.opus-growth.com/mcp
  - status: 200
    url: https://opus-growth.com/
  reason: partner-login
  state: gated
created: '2026-11-20'
description: Opus Growth provides AI‑powered tools to connect and manage advertising accounts across major platforms. Their platform helps marketers set up campaigns, track conversions, generate reports, and identify wasted budget, all through a unified interface that leverages machine learning to optimise ad spend and performance.
image: https://opus-growth.com/og/home.png
layout: provider
modified: '2026-11-20'
name: Opus Growth
nav: Providers
network: true
overview: 'Opus Growth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Artificial Intelligence, Marketing, Software-as-a-Service, and Platform.


  Opus Growth''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: Opus Growth Plans Pricing
  plan_count: 4
  slug: opus-growth-com-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 23.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Opus Growth Domain Security
  slug: opus-growth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Opus Growth Vulnerability Disclosure
  slug: opus-growth-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: opus-growth-com
tags:
- Advertising
- Artificial Intelligence
- Marketing
- Software-as-a-Service
- Platform
- Company
website: https://opus-growth.com/
---
