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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for PPT.AI providing endpoints to create tasks, generate content, templates and download presentations.
  name: PPT.AI API
  slug: pptai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ppt-ai/plans/ppt-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ppt-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ppt-ai/well-known/ppt-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ppt-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ppt-ai/hosts/ppt-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ppt-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ppt-ai/vendors/ppt-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ppt-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ppt.ai/terms-conditions
- group: start
  title: ''
  type: SignUp
  url: https://ppt.ai/register?back=https%3A%2F%2Fppt.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ppt.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://ppt.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ppt.ai/doc
- group: company
  title: ''
  type: Blog
  url: https://ppt.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ppt.ai/
- group: auth
  href: https://artifacts.apis.io/ppt-ai/security/ppt-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ppt-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ppt.ai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://developer.ppt.ai/api/mcp
  - status: 200
    url: https://ppt.ai/
  reason: partner-login
  state: gated
created: '2026-11-21'
description: PPT AI is an AI‑powered presentation creation platform that transforms user‑provided content into professional slide decks in minutes. It offers multiple templates, supports various input formats (DOC, PDF, TXT, Markdown) and output options (PPT, PPTX, PDF), and provides free and paid plans for individuals and teams.
image: https://asset.ppt.ai/home/images/ppt.ai-logo-whitebgbig.png
layout: provider
modified: '2026-11-21'
name: PPT AI
nav: Providers
network: true
overview: 'PPT AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Presentation, Productivity, Software-as-a-Service, and Automation.


  PPT AI''s developer surface includes signup flow, pricing, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: PPT AI Plans Pricing
  plan_count: 4
  slug: ppt-ai-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 23.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PPT AI Domain Security
  slug: ppt-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ppt-ai
tags:
- Artificial Intelligence
- Presentation
- Productivity
- Software-as-a-Service
- Automation
website: https://ppt.ai/
---
