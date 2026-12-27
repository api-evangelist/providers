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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
  score: 5.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/gethrbr-com/plans/gethrbr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gethrbr-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/gethrbr-com/cli/gethrbr-com-cli.yml
  title: ''
  type: CLI
  url: cli/gethrbr-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/gethrbr-com/llms/gethrbr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gethrbr-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gethrbr-com/hosts/gethrbr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gethrbr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gethrbr-com/vendors/gethrbr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gethrbr-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gethrbr.com/legal/terms
- group: start
  title: ''
  type: Login
  url: https://app.gethrbr.com/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://gethrbr.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/gethrbr-com/security/gethrbr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gethrbr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gethrbr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gethrbr.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://gethrbr.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://gethrbr.com/blog
- group: operate
  title: ''
  type: Support
  url: https://gethrbr.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gethrbr.com/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gethrbr
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gethrbr/deckhand
coverage:
  checked: '2026-11-10'
  detail: Provider docs are rendered via JavaScript shell with no machine‑readable OpenAPI/AsyncAPI spec discovered.
  evidence:
  - status: 200
    url: https://gethrbr.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Harbor is shared memory for engineering teams using AI coding agents. It learns from coding sessions and, if you connect them, the threads, pull requests and calls where decisions get made, hands each agent only the facts that apply to the task in front of it, and takes back what the session learned. This platform provides a centralized knowledge base for AI agents to collaborate efficiently across development workflows.
image: https://gethrbr.com/og/home.png?v=1b8uuwh
layout: provider
modified: '2026-11-09'
name: Harbor
nav: Providers
network: true
overview: 'Harbor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, Knowledge Base, Developer Tools, and Team Productivity.


  Harbor''s developer surface includes CLI, getting-started guide, documentation, pricing, engineering blog, support, and 11 more developer resources.'
plans:
- name: Harbor Plans Pricing
  plan_count: 3
  slug: gethrbr-com-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 27.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.29
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gethrbr-com/gethrbr-com-2026-12-08T212059.png
security:
- kind: domain-security
  name: Harbor Domain Security
  slug: gethrbr-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gethrbr-com
tags:
- Artificial Intelligence
- Collaboration
- Knowledge Base
- Developer Tools
- Team Productivity
- Company
website: https://gethrbr.com/
---
