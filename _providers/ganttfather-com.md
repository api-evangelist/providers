---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for projects, tasks, dependencies, and resources as documented
  name: GanttFather API
  slug: ganttfather-api
- baseURL: https://api.ganttfather.com
  baseurl_source: declared
  description: 'GanttFather API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: GanttFather API
  slug: ganttfather-com-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/ganttfather-com/rate-limits/ganttfather-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ganttfather-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ganttfather-com/plans/ganttfather-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ganttfather-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ganttfather-com/rules/ganttfather-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ganttfather-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ganttfather-com/vocabulary/ganttfather-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ganttfather-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/ganttfather-com/changelog/ganttfather-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ganttfather-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/ganttfather-com/conventions/ganttfather-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ganttfather-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/ganttfather-com/conventions/ganttfather-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ganttfather-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ganttfather-com/authentication/ganttfather-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ganttfather-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ganttfather-com/conformance/ganttfather-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ganttfather-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ganttfather-com/llms/ganttfather-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ganttfather-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ganttfather-com/mcp/ganttfather-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ganttfather-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ganttfather-com/well-known/ganttfather-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ganttfather-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ganttfather-com/hosts/ganttfather-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ganttfather-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ganttfather-com/vendors/ganttfather-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ganttfather-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ganttfather.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ganttfather.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://ganttfather.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://ganttfather.com/docs/mcp/
- group: operate
  title: ''
  type: ChangeLog
  url: https://ganttfather.com/releases/
- group: auth
  href: https://artifacts.apis.io/ganttfather-com/security/ganttfather-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ganttfather-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ganttfather.com/
coverage:
  checked: '2026-11-09'
  detail: API documentation page is HTML without a machine‑readable OpenAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://ganttfather.com/docs/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: GanttFather provides free online Gantt chart software for planning projects such as construction sites, software releases, marketing campaigns, and events. It offers live editing, view‑only links, templates, Excel import/export, Azure DevOps sync, and AI assistants, and is usable without creating an account.
image: https://ganttfather.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ganttfather.com.
  name: GanttFather MCP Server
  slug: ganttfather-com-mcp-yml
modified: '2026-11-09'
name: GanttFather
nav: Providers
network: true
overview: 'GanttFather is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Gantt Chart, Project Management, Collaboration, Templates, and AI Assistant.


  The GanttFather catalog on APIs.io includes 1 Spectral governance ruleset.


  GanttFather''s developer surface includes changelog, authentication, pricing, documentation, and 17 more developer resources.'
plans:
- name: GanttFather Plans Pricing
  plan_count: 3
  slug: ganttfather-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: GanttFather Rate Limits
  slug: ganttfather-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: GanttFather API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: ganttfather-com-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    base: 33.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.95
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.8
    catalog_earned_first_party: 24.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 20.9
    discoverability: 76.7
    operational_transparency: 42.9
  previous_composite: 33.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ganttfather-com/ganttfather-com-2026-12-08T211359.png
security:
- kind: authentication
  name: GanttFather Authentication
  slug: ganttfather-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GanttFather Domain Security
  slug: ganttfather-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ganttfather-com
tags:
- Gantt Chart
- Project Management
- Collaboration
- Templates
- AI Assistant
- Free Software
website: https://ganttfather.com/
---
