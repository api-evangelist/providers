---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
  score: 19.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sqmem-top/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/sqmem-top/cli/sqmem-top-cli.yml
  title: ''
  type: CLI
  url: cli/sqmem-top-cli.yml
- group: auth
  href: https://artifacts.apis.io/sqmem-top/authentication/sqmem-top-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sqmem-top-authentication.yml
- group: agent
  href: https://artifacts.apis.io/sqmem-top/llms/sqmem-top-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sqmem-top-llms.txt
- group: agent
  href: https://artifacts.apis.io/sqmem-top/well-known/sqmem-top-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sqmem-top-well-known.yml
- group: other
  href: https://artifacts.apis.io/sqmem-top/hosts/sqmem-top-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sqmem-top-hosts.yml
- group: other
  href: https://artifacts.apis.io/sqmem-top/vendors/sqmem-top-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sqmem-top-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nuto.sqmem.top/terms
- group: operate
  title: ''
  type: Support
  url: https://nuto.sqmem.top/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nuto.sqmem.top/privacy
- group: company
  title: ''
  type: Blog
  url: https://nuto.sqmem.top/blog
- group: auth
  href: https://artifacts.apis.io/sqmem-top/security/sqmem-top-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sqmem-top-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sqmem.top/
coverage:
  checked: '2026-11-25'
  detail: Provider docs at https://nuto.sqmem.top/calendar return HTML with no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://nuto.sqmem.top/calendar
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Nuto is an AI‑enhanced team collaboration platform that helps groups organize tasks, share progress, and communicate across devices. The service offers flexible plans, calendar integration, and AI‑driven assistance to automate planning and keep work aligned. Launched in 2026, Nuto combines task management, real‑time discussion, and intelligent suggestions to boost productivity for remote and hybrid teams.
image: https://nuto.sqmem.top/og/landing-20261024.en.png
layout: provider
modified: '2026-11-25'
name: Nuto
nav: Providers
network: true
overview: 'Nuto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Artificial Intelligence, Productivity, Task Management, and Teamwork.


  Nuto''s developer surface includes CLI, authentication, support, engineering blog, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 15.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.63
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: unknown
    skills: unknown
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
  name: Nuto Authentication
  slug: sqmem-top-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nuto Domain Security
  slug: sqmem-top-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sqmem-top
tags:
- Collaboration
- Artificial Intelligence
- Productivity
- Task Management
- Teamwork
website: https://sqmem.top/
---
