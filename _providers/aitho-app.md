---
access_model:
  confidence: medium
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/aitho-app/plans/aitho-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aitho-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aitho-app/llms/aitho-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aitho-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/aitho-app/well-known/aitho-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aitho-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/aitho-app/hosts/aitho-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aitho-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/aitho-app/vendors/aitho-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aitho-app-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aitho.app/press
- group: docs
  title: ''
  type: Documentation
  url: https://aitho.app/guides/
- group: auth
  href: https://artifacts.apis.io/aitho-app/security/aitho-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aitho-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aitho.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://aitho.app/pricing
- group: operate
  title: ''
  type: Support
  url: https://aitho.app/support
- group: start
  title: ''
  type: GettingStarted
  url: https://aitho.app/start
- group: auth
  title: ''
  type: Security
  url: https://aitho.app/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Aitho-app
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aitho-app/aitho-claude-plugin
coverage:
  checked: '2026-11-01'
  detail: Public website provides only presentation guides and no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://aitho.app/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: You know your material. The hard part is delivering it when the room is watching. Aitho keeps your words in front of you as you speak (a voice-following teleprompter), moves your slides with you, keeps your notes private, and gives you a grounded private answer when a question comes.
image: https://aitho.app/og.jpg
layout: provider
modified: '2026-11-01'
name: Aitho
nav: Providers
network: true
overview: 'Aitho is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Teleprompter, Presentation, Voice Control, and Productivity.


  Aitho''s developer surface includes documentation, pricing, support, getting-started guide, and 11 more developer resources.'
plans:
- name: Aitho Plans Pricing
  plan_count: 3
  slug: aitho-app-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Aitho Rate Limits
  slug: aitho-app-rate-limits
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 15.1
      score: 14.5
      weight: 0.15
    base: 20.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.66
  coverage:
    artifact_dirs: 22
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aitho-app/aitho-app-2026-12-08T092435.png
security:
- kind: authentication
  name: Aitho Authentication
  slug: aitho-app-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Aitho Domain Security
  slug: aitho-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aitho-app
tags:
- Artificial Intelligence
- Teleprompter
- Presentation
- Voice Control
- Productivity
website: https://aitho.app/
---
