---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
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
- description: API for TeamShared platform, documented at the developer portal.
  name: TeamShared API
  slug: teamshared-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/teamshared-com/authentication/teamshared-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teamshared-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/teamshared-com/llms/teamshared-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teamshared-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/teamshared-com/well-known/teamshared-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teamshared-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/teamshared-com/hosts/teamshared-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teamshared-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/teamshared-com/vendors/teamshared-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/teamshared-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://teamshared.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://teamshared.com/setup
- group: auth
  href: https://artifacts.apis.io/teamshared-com/security/teamshared-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamshared-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teamshared.com/
- group: docs
  title: ''
  type: Documentation
  url: https://teamshared.com/docs
- group: company
  title: ''
  type: Blog
  url: https://teamshared.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://teamshared.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teamshared.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teamshared.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://teamshared.com/security
coverage:
  checked: '2026-11-25'
  detail: Documentation is HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://teamshared.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: TeamShared provides an agentic business process memory and execution platform for organizations. It enables capture, structuring, and recall of work across humans and AI agents via a shared memory, supporting playbooks, skills, and task automation. The service offers a console for humans and APIs for agents, with integrations for popular models like Claude, Codex, Gemini, and more, targeting any organization seeking coordinated AI‑augmented workflows.
layout: provider
modified: '2026-11-25'
name: TeamShared
nav: Providers
network: true
overview: 'TeamShared is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Workflows, and Memory.


  TeamShared''s developer surface includes authentication, getting-started guide, documentation, engineering blog, pricing, and 10 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 21.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TeamShared Authentication
  slug: teamshared-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TeamShared Domain Security
  slug: teamshared-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: teamshared-com
tags:
- Company
- Artificial Intelligence
- Automation
- Workflows
- Memory
website: https://teamshared.com/
---
