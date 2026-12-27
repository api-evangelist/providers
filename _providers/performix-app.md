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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Performix Agentic Access
  operation_count: 8
  slug: performix-app-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://performix.app
  baseurl_source: declared
  description: Performix's public marketing/content surface.
  name: Performix Performix Site API
  slug: performix-app-performix-site-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/performix-app/agentic-access/performix-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/performix-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/performix-app/plans/performix-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/performix-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/performix-app/rules/performix-app-rules.yml
  title: ''
  type: Spectral
  url: rules/performix-app-rules.yml
- group: design
  href: https://artifacts.apis.io/performix-app/vocabulary/performix-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/performix-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/performix-app/errors/performix-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/performix-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/performix-app/conformance/performix-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/performix-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/performix-app/llms/performix-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/performix-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/performix-app/mcp/performix-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/performix-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/performix-app/well-known/performix-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/performix-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/performix-app/hosts/performix-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/performix-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/performix-app/vendors/performix-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/performix-app-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://performix.app/trust
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.performix.app/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.performix.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/performix-app/security/performix-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/performix-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://performix.app/
- group: docs
  title: ''
  type: Documentation
  url: https://performix.app/about?view=who-we-are
- group: commercial
  title: ''
  type: Pricing
  url: https://performix.app/pricing
- group: operate
  title: ''
  type: Support
  url: https://performix.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://performix.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://performix.app/terms
created: '2026-11-20'
description: Performix provides performance analytics and AI-driven insights for organizations, helping leaders measure outcomes such as sales, customer satisfaction, and employee turnover. Founded by former Google People Operations engineers, the platform combines data science with people analytics to deliver actionable recommendations. It offers use‑case specific dashboards, a self‑service analytics portal, and integrates with HR and business systems to improve decision‑making across executive, manager, and coach roles.
image: https://performix.app/opengraph-image?e2b490c76e4373e1
layout: provider
mcp_servers:
- description: Remote MCP server at performix.app.
  name: Performix MCP Server
  slug: performix-app-mcp-yml
modified: '2026-11-20'
name: Performix
nav: Providers
network: true
overview: 'Performix publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Performix Site API. Tagged areas include Company, Analytics, Artificial Intelligence, People Analytics, and Performance.


  The Performix catalog on APIs.io includes 1 Spectral governance ruleset.


  Performix''s developer surface includes getting-started guide, API reference, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: Performix Plans Pricing
  plan_count: 4
  slug: performix-app-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Performix API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: performix-app-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    base: 37.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.76
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 41.5
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 19.8
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Performix Domain Security
  slug: performix-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: performix-app
tags:
- Company
- Analytics
- Artificial Intelligence
- People Analytics
- Performance
website: https://performix.app/
---
