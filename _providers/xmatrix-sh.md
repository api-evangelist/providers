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
    agent_skills: documented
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
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/xmatrix-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/xmatrix-sh/plans/xmatrix-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xmatrix-sh-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/xmatrix-sh/cli/xmatrix-sh-cli.yml
  title: ''
  type: CLI
  url: cli/xmatrix-sh-cli.yml
- group: agent
  href: https://artifacts.apis.io/xmatrix-sh/llms/xmatrix-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xmatrix-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/xmatrix-sh/hosts/xmatrix-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xmatrix-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/xmatrix-sh/vendors/xmatrix-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xmatrix-sh-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://xmatrix.sh/console
- group: start
  title: ''
  type: Login
  url: https://xmatrix.sh/login
- group: auth
  href: https://artifacts.apis.io/xmatrix-sh/security/xmatrix-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xmatrix-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xmatrix.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://xmatrix.sh/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://xmatrix.sh/pricing.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xmatrix.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xmatrix.sh/privacy
- group: operate
  title: ''
  type: Support
  url: https://xmatrix.sh/support
coverage:
  checked: '2026-11-29'
  detail: Documentation pages render via JavaScript, providing no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://xmatrix.sh/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: xMatrix is a multi‑agent collaboration platform that lets people and AI work together on live documents in real time. Built and operated by MadeByRobot, LLC, it offers agents that can edit, comment, and run code across macOS, Windows, iPhone, Android, and browsers. Users can download the desktop app or use the web interface, manage spaces, and integrate with various AI services. The platform emphasizes transparency, versioned changes, and secure, signed‑in access for both humans and agents.
image: https://xmatrix.page/brand/xmatrix-share-card.jpg
layout: provider
modified: '2026-11-28'
name: xMatrix
nav: Providers
network: true
overview: 'xMatrix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Artificial Intelligence, Real-Time, Multi-Agent, and Productivity.


  xMatrix''s developer surface includes CLI, sandbox, documentation, pricing, support, and 10 more developer resources.'
plans:
- name: xMatrix Plans Pricing
  plan_count: 2
  slug: xmatrix-sh-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 23.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.72
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: xMatrix Domain Security
  slug: xmatrix-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xmatrix-sh
tags:
- Collaboration
- Artificial Intelligence
- Real-Time
- Multi-Agent
- Productivity
- Platform
website: https://xmatrix.sh/
---
