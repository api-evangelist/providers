---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for job search, resume tailoring and cover letter generation via Workopia MCP.
  name: Workopia Jobs API
  slug: workopia-jobs-api
artifact_total: 4
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://workopia.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://workopia.io/privacy
- group: commercial
  href: https://artifacts.apis.io/workopia-io/plans/workopia-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workopia-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/workopia-io/authentication/workopia-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workopia-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/workopia-io/llms/workopia-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workopia-io-llms.txt
- group: other
  href: https://artifacts.apis.io/workopia-io/a2a/workopia-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/workopia-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/workopia-io/well-known/workopia-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workopia-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/workopia-io/hosts/workopia-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workopia-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/workopia-io/vendors/workopia-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/workopia-io-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workopia
- group: company
  title: ''
  type: Blog
  url: https://workopia.io/blog/ai-resume-tailor-every-job
- group: start
  title: ''
  type: GettingStarted
  url: https://workopia.io/docs/mcp-jobs
- group: auth
  href: https://artifacts.apis.io/workopia-io/security/workopia-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workopia-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://workopia.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://workopia.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://workopia.io/resources
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://workopia.io/api/mcp
  - status: 200
    url: https://workopia.io/
  reason: partner-login
  state: gated
created: '2026-11-28'
description: Workopia is an AI‑powered job search platform that aggregates millions of job postings directly from employer career pages, eliminating middlemen. Owned by HREAAI PTY LLC (Héra AI), it offers global hiring data, AI‑driven resume assistance, and integrates with ChatGPT and Claude for conversational job searching. The service provides pricing tiers, hiring intelligence dashboards, and supports remote, casual, and graduate positions across many countries.
image: https://workopia.io/og-main-card.png
layout: provider
modified: '2026-11-28'
name: Workopia
nav: Providers
network: true
overview: 'Workopia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Job Search, Artificial Intelligence, Hiring Data, Remote Work, and Career Platform.


  Workopia''s developer surface includes authentication, engineering blog, getting-started guide, pricing, support, and 11 more developer resources.'
plans:
- name: Workopia Plans Pricing
  plan_count: 7
  slug: workopia-io-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 24.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.05
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.1
  provenance:
    mcp: derived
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
- kind: authentication
  name: Workopia Authentication
  slug: workopia-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Workopia Domain Security
  slug: workopia-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: workopia-io
tags:
- Job Search
- Artificial Intelligence
- Hiring Data
- Remote Work
- Career Platform
website: https://workopia.io/
---
