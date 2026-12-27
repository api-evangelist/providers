---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MFlow provides an AI‑powered delivery intelligence platform with agents for planning, coding, reviewing, and knowledge management.
  name: MFlow API
  slug: mflow-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/m-flow-io/hosts/m-flow-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/m-flow-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/m-flow-io/vendors/m-flow-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/m-flow-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/m-flow-io/security/m-flow-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/m-flow-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://m-flow.io/
- group: docs
  title: ''
  type: Documentation
  url: https://app.m-flow.io/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.m-flow.io/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.m-flow.io/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.m-flow.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.m-flow.io/terms-condition
coverage:
  checked: '2026-11-17'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://app.m-flow.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: MFlow provides an AI‑powered delivery intelligence platform that equips software teams with autonomous agents to plan work, generate code, review pull requests, and manage project knowledge. The service integrates with tools like Jira, Trello, Slack and GitHub, offering a sandboxed MCP (Model Context Protocol) for external AI clients. It aims to streamline engineering workflows through AI agents that act, not just track, delivering free tier access without credit‑card requirements.
image: https://www.m-flow.io/social-logo.png
layout: provider
modified: '2026-11-17'
name: MFlow
nav: Providers
network: true
overview: 'MFlow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Project Management, Collaboration, and Software Development.


  MFlow''s developer surface includes documentation and 8 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.83
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/m-flow-io/m-flow-io-2026-12-08T225642.png
security:
- kind: domain-security
  name: MFlow Domain Security
  slug: m-flow-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: m-flow-io
tags:
- Artificial Intelligence
- Automation
- Project Management
- Collaboration
- Software Development
website: https://m-flow.io/
---
