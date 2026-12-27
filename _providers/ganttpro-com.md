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
- description: Machine Control Protocol (MCP) server providing streamable HTTP API with OAuth 2.1 PKCE for AI‑agent integration and 38 tools to manage Gantt projects.
  name: GanttPRO MCP
  slug: ganttpro-mcp
artifact_total: 3
common:
- group: operate
  title: ''
  type: Support
  url: https://help.ganttpro.com/
- group: commercial
  href: https://artifacts.apis.io/ganttpro-com/plans/ganttpro-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ganttpro-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ganttpro-com/well-known/ganttpro-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ganttpro-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ganttpro-com/hosts/ganttpro-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ganttpro-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ganttpro-com/vendors/ganttpro-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ganttpro-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ganttpro.com/terms-of-use/
- group: auth
  title: ''
  type: Security
  url: https://ganttpro.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ganttpro.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://blog.ganttpro.com/en/
- group: auth
  href: https://artifacts.apis.io/ganttpro-com/security/ganttpro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ganttpro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ganttpro.com/mcp/
- group: docs
  title: ''
  type: Documentation
  url: https://ganttpro.com/mcp/
- group: docs
  title: ''
  type: APIReference
  url: https://ganttpro.com/mcp/
- group: start
  title: ''
  type: GettingStarted
  url: https://ganttpro.com/mcp/
- group: commercial
  title: ''
  type: Pricing
  url: https://ganttpro.com/mcp/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.ganttpro.com/mcp
  - status: 403
    url: https://ganttpro.com/mcp
  - status: 200
    url: https://ganttpro.com/mcp/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: GanttPRO provides an online Gantt chart and project management platform that enables teams to plan, schedule, and collaborate on projects using visual timelines. The MCP (Machine Control Protocol) extends the service with AI‑agent integration, allowing automated task creation, status updates, and project data retrieval via a streamable HTTP API secured with OAuth 2.1 and PKCE. The platform supports 38 tools for reading and updating Gantt projects, tasks, and dates, and offers extensive documentation, pricing, and multilingual support.
image: https://cdn.ganttpro.com/statics/media/images/opengraph/og-image.png
layout: provider
modified: '2026-12-23'
name: GanttPRO
nav: Providers
network: true
overview: 'GanttPRO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Project Management, Gantt Chart, Collaboration, and AI Integration.


  GanttPRO''s developer surface includes support, engineering blog, documentation, API reference, getting-started guide, pricing, and 9 more developer resources.'
plans:
- name: GanttPRO Plans Pricing
  plan_count: 4
  slug: ganttpro-com-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 25.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GanttPRO Domain Security
  slug: ganttpro-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ganttpro-com
tags:
- Company
- Project Management
- Gantt Chart
- Collaboration
- AI Integration
website: https://ganttpro.com/mcp/
---
