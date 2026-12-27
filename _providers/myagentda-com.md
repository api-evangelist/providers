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
  band: agent-aware
  dimensions:
    agent_card: near-conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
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
  score: 27.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented at the provider's documentation site.
  name: Agentda API
  slug: agentda-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/myagentda-com/conformance/myagentda-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myagentda-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/myagentda-com/llms/myagentda-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myagentda-com-llms.txt
- group: other
  href: https://artifacts.apis.io/myagentda-com/a2a/myagentda-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/myagentda-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/myagentda-com/well-known/myagentda-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myagentda-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/myagentda-com/hosts/myagentda-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myagentda-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/myagentda-com/vendors/myagentda-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myagentda-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myagentda.com/en/datenschutz
- group: start
  title: ''
  type: Login
  url: https://myagentda.com/en/login
- group: docs
  title: ''
  type: Documentation
  url: https://myagentda.com/en/docs
- group: auth
  href: https://artifacts.apis.io/myagentda-com/security/myagentda-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myagentda-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myagentda.com/
coverage:
  checked: '2026-11-18'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable contract discovery.
  evidence:
  - status: 200
    url: https://myagentda.com/en/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Agentda provides a conversational task management platform where the AI agent acts as the user interface. Users interact via natural language to create, delegate, and track tasks without a traditional UI. The service integrates with Claude and other AI models via MCP, supports guest collaboration through email links, and stores data securely in PostgreSQL in Frankfurt. It offers a free tier for solo users and paid plans for teams, with features like topic-based knowledge sharing, form-driven task inputs, and seamless integration with Slack, Teams, and other tools.
image: https://myagentda.com/en/opengraph-image?c30a34014879e93e
layout: provider
modified: '2026-11-18'
name: Agentda
nav: Providers
network: true
overview: 'Agentda is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Task Management, Agent Integration, solo users, MCP connector, and shared knowledge.


  Agentda''s developer surface includes documentation and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 15.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Agentda Domain Security
  slug: myagentda-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: myagentda-com
tags:
- Task Management
- Agent Integration
- solo users
- MCP connector
- shared knowledge
website: https://myagentda.com/
---
