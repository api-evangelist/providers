---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sherpa provides AI‑powered website platform APIs as described on their documentation site.
  name: Sherpa API
  slug: sherpa-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/withsherpa-ai/plans/withsherpa-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/withsherpa-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/withsherpa-ai/llms/withsherpa-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withsherpa-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/withsherpa-ai/well-known/withsherpa-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/withsherpa-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/withsherpa-ai/hosts/withsherpa-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/withsherpa-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/withsherpa-ai/vendors/withsherpa-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/withsherpa-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.withsherpa.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withsherpa.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://www.withsherpa.ai/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withsherpa
- group: auth
  href: https://artifacts.apis.io/withsherpa-ai/security/withsherpa-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withsherpa-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.withsherpa.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.withsherpa.ai/pricing
- group: company
  title: ''
  type: About
  url: https://www.withsherpa.ai/about
- group: other
  href: https://artifacts.apis.io/withsherpa-ai/privacy/withsherpa-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/withsherpa-ai-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://withsherpa.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.withsherpa.ai/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-29'
  detail: Documentation pages are JavaScript‑rendered and no OpenAPI spec is accessible via GET.
  evidence:
  - status: 404
    url: https://www.withsherpa.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Sherpa provides an AI‑powered website platform that enables teams and agents to manage, build, and personalize web pages through natural language commands. Backed by Y‑Combinator, Sherpa integrates with tools like Claude, ChatGPT, and Slack, offering features such as experiments, page building, adaptation, and pricing plans. The service aims to turn design briefs into production‑ready sites, supporting collaboration and rapid iteration for modern digital teams.
image: https://www.withsherpa.ai/_sherpa/assets/static/marketing/website/social-card-sticker-desk.png
layout: provider
modified: '2026-10-29'
name: Sherpa
nav: Providers
network: true
overview: 'Sherpa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Website Platform, Low-Code, and Collaboration.


  Sherpa''s developer surface includes pricing and 15 more developer resources.'
plans:
- name: Sherpa Plans Pricing
  plan_count: 2
  slug: withsherpa-ai-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 15.1
      score: 12.8
      weight: 0.15
    base: 19.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 19.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/withsherpa-ai/withsherpa-ai-2026-11-03T150219.png
security:
- kind: domain-security
  name: Sherpa Domain Security
  slug: withsherpa-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: withsherpa-ai
tags:
- Company
- Artificial Intelligence
- Website Platform
- Low-Code
- Collaboration
website: https://www.withsherpa.ai/
---
