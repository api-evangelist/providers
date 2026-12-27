---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 1
  name: Brex Agentic Access
  operation_count: 52
  slug: brex-agentic-access
  summary_line: 52 operations · 27 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://platform.brexapis.com
  baseurl_source: spec
  description: The Budget Programs API from Brex — 2 operation(s) for budget programs.
  name: Brex Budget Programs API
  slug: brex-budget-programs-api
- baseURL: https://platform.brexapis.com
  baseurl_source: spec
  description: The Budgets API from Brex — 6 operation(s) for budgets.
  name: Brex Budgets API
  slug: brex-budgets-api
- baseURL: https://platform.brexapis.com
  baseurl_source: spec
  description: The Spend Limits API from Brex — 3 operation(s) for spend limits.
  name: Brex Spend Limits API
  slug: brex-spend-limits-api
- baseURL: https://api.brex.com
  baseurl_source: spec
  description: Endpoints for card management.
  name: Brex Cards API
  slug: brex-cards-api
- baseURL: https://api.brex.com
  baseurl_source: spec
  description: The Companies API from Brex — 1 operation(s) for companies.
  name: Brex Companies API
  slug: brex-companies-api
- baseURL: https://api.brex.com
  baseurl_source: spec
  description: Endpoints for cost center management.
  name: Brex Cost Centers API
  slug: brex-cost-centers-api
- baseURL: https://api.brex.com
  baseurl_source: spec
  description: Endpoints for department management.
  name: Brex Departments API
  slug: brex-departments-api
- baseURL: https://api.brex.com
  baseurl_source: spec
  description: Endpoints for legal entities.
  name: Brex Legal Entities API
  slug: brex-legal-entities-api
- baseURL: https://api.brex.com
  baseurl_source: spec
  description: Endpoints for location management.
  name: Brex Locations API
  slug: brex-locations-api
- baseURL: https://api.brex.com
  baseurl_source: spec
  description: Endpoints for title management.
  name: Brex Titles API
  slug: brex-titles-api
- baseURL: https://api.brex.com
  baseurl_source: spec
  description: Endpoints for user management.
  name: Brex Users API
  slug: brex-users-api
artifact_total: 24
asyncapis:
- description: 'AsyncAPI 2.6 description of the Brex Webhooks surface. Brex uses webhooks to deliver real-time notifications when events happen in the accounts that you manage. Subscribers register an HTTPS callback '
  name: Brex Webhooks API
  slug: brex-webhooks-asyncapi
collections:
- collection_type: open
  name: Brex Budgets Budget Programs API
  slug: open-brex-budget-programs-api
- collection_type: open
  name: Brex Budget Programs Budgets API
  slug: open-brex-budgets-api
- collection_type: open
  name: Brex Budgets Budget Programs Spend Limits API
  slug: open-brex-spend-limits-api
- collection_type: open
  name: Brex Budgets API
  slug: open-brex
common:
- group: commercial
  href: https://artifacts.apis.io/brex/plans/brex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/brex/rate-limits/brex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brex/finops/brex-finops.yml
  title: ''
  type: FinOps
  url: finops/brex-finops.yml
- group: other
  href: https://artifacts.apis.io/brex/capabilities/brex-capability-edges.yml
  title: Brex Business Capability Map
  type: CapabilityMap
  url: capabilities/brex-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/brex/agentic-access/brex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/brex/security/brex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/brex/authentication/brex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brex-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brexhq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brexhq
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.brex.com/llms.txt
created: '2024-11-12'
description: Brex is the first fully unified spend platform with global corporate cards, expense management, reimbursements, travel, and bill pay. Brex makes it easy for finance teams to control all of their spend, all in one place. Using the Brex API, you can power your internal tools and create custom workflows.
finops:
- has_sources: false
  method: generated
  name: Brex Finops
  primary_unit: request
  service_category: API
  slug: brex-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brex.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.brex.com over HTTP.
  name: Brex MCP Server
  slug: brex
modified: '2026-05-30'
name: Brex
nav: Providers
network: true
overview: 'Brex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Budget Programs API, Budgets API, Spend Limits API, and 8 more. Tagged areas include Bill Pay, Corporate Cards, Expenses, Reimbursement, and Spending.


  The Brex catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Brex''s developer surface includes authentication and 9 more developer resources.'
plans:
- name: Brex Plans Pricing
  plan_count: 3
  slug: brex-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Brex Rate Limits
  slug: brex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Brex — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: brex-asyncapi-spectral-rules
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.99
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.8
    catalog_earned_first_party: 0.0
    catalog_gap: 73.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 45.5
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 11.9
  previous_composite: 22.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 12
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/brex/brex-2026-06-20T173653.png
security:
- kind: authentication
  name: Brex Authentication
  slug: brex-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Brex Domain Security
  slug: brex-domain-security
  summary_line: TLSv1.3 · DMARC
slug: brex
tags:
- Bill Pay
- Corporate Cards
- Expenses
- Reimbursement
- Spending
- Accounting
- Expense Management
---
