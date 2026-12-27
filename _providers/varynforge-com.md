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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented at VarynForge developer docs.
  name: VarynForge API
  slug: varynforge-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/varynforge-com/plans/varynforge-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/varynforge-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/varynforge-com/llms/varynforge-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/varynforge-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/varynforge-com/well-known/varynforge-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/varynforge-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/varynforge-com/hosts/varynforge-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/varynforge-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/varynforge-com/vendors/varynforge-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/varynforge-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.varynforge.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.varynforge.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.varynforge.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.varynforge.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VarynForge
- group: docs
  title: ''
  type: Documentation
  url: https://www.varynforge.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.varynforge.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.varynforge.com/blog
- group: auth
  href: https://artifacts.apis.io/varynforge-com/security/varynforge-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/varynforge-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://varynforge.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://app.varynforge.com/api/mcp
  - status: 401
    url: https://app.varynforge.com/api/graphql
  - status: 200
    url: https://varynforge.com/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: VarynForge provides an agent‑native SEO research platform that delivers actionable keyword insights, content briefs, and site‑wide research plans. Built to eliminate guesswork, it offers precision, clarity and ready‑to‑execute content strategies for solo creators, teams and agencies. The service integrates with AI agents like Claude, ChatGPT and Cursor, delivering real‑time data for SEO optimization across projects.
image: https://www.varynforge.com/og-default.png
layout: provider
modified: '2026-11-27'
name: VarynForge
nav: Providers
network: true
overview: 'VarynForge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Content, Marketing, and Automation.


  VarynForge''s developer surface includes signup flow, pricing, documentation, changelog, engineering blog, and 10 more developer resources.'
plans:
- name: VarynForge Plans Pricing
  plan_count: 5
  slug: varynforge-com-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VarynForge Domain Security
  slug: varynforge-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: varynforge-com
tags:
- SEO
- Artificial Intelligence
- Content
- Marketing
- Automation
website: https://varynforge.com/
---
