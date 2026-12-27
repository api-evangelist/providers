---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: QuotaPath Agentic Access
  operation_count: 18
  slug: quotapath-agentic-access
  summary_line: 18 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.quotapath.com/v1
  baseurl_source: declared
  description: The data API from QuotaPath — 1 operation(s) for data.
  name: QuotaPath Data API
  phrasing_intents:
  - id: data_bulk-import_create
    intent: Import a batch of data from a source
    question: How do I bulk import records from Salesforce into QuotaPath?
  phrasing_ops: 1
  slug: quotapath-data-api
- baseURL: https://api.quotapath.com/v1
  baseurl_source: declared
  description: The deal API from QuotaPath — 3 operation(s) for deal.
  name: QuotaPath Deal API
  phrasing_intents:
  - id: deal_list
    intent: List all QuotaPath deals page by page
    question: What deals are in my QuotaPath account?
  - id: deal_create
    intent: Create a deal
    question: How do I create a deal for a user with its values?
  - id: deal_bulk_create
    intent: Create many deals at once
    question: Can I create several deals in one request?
  - id: deal
    intent: Get a deal
    question: What values does a specific deal have?
  - id: deal_update
    intent: Replace a deal's values
    question: How do I overwrite all values of a deal?
  - id: deal_partial_update
    intent: Update a deal's values
    question: Can I change just one field of a deal?
  - id: deal_delete
    intent: Delete a deal
    question: How do I delete a deal?
  phrasing_ops: 7
  slug: quotapath-deal-api
- baseURL: https://api.quotapath.com/v1
  baseurl_source: declared
  description: The path API from QuotaPath — 2 operation(s) for path.
  name: QuotaPath Path API
  phrasing_intents:
  - id: path_quota_assignments_list
    intent: List quota assignments on a path
    question: Which quota assignments exist on a given path?
  - id: path_quota_assignments_create
    intent: Assign quota to a path
    question: How do I assign a quota to a path?
  - id: path_quota_values_list
    intent: List quota values on a path
    question: What quota values are set on a path?
  - id: path_quota_values_create
    intent: Set quota values on a path
    question: How do I set the quota values on a path?
  phrasing_ops: 4
  slug: quotapath-path-api
- baseURL: https://api.quotapath.com/v1
  baseurl_source: declared
  description: The payout API from QuotaPath — 3 operation(s) for payout.
  name: QuotaPath Payout API
  phrasing_intents:
  - id: payout_list
    intent: List all payouts
    question: Which payouts have been processed?
  - id: payout_resolved_list
    intent: List resolved payouts
    question: Which payouts have been resolved?
  - id: payout_unresolved_list
    intent: List unresolved payouts
    question: Which payouts are still pending?
  phrasing_ops: 3
  slug: quotapath-payout-api
- baseURL: https://api.quotapath.com/v1
  baseurl_source: declared
  description: The plan API from QuotaPath — 1 operation(s) for plan.
  name: QuotaPath Plan API
  phrasing_intents:
  - id: plan_list
    intent: List billing plans
    question: What billing plans are available for my account?
  phrasing_ops: 1
  slug: quotapath-plan-api
- baseURL: https://api.quotapath.com/v1
  baseurl_source: declared
  description: The team API from QuotaPath — 1 operation(s) for team.
  name: QuotaPath Team API
  phrasing_intents:
  - id: team_list
    intent: List the workspace team
    question: Who are the members and managers of my workspace team?
  phrasing_ops: 1
  slug: quotapath-team-api
- baseURL: https://api.quotapath.com/v1
  baseurl_source: declared
  description: The user API from QuotaPath — 1 operation(s) for user.
  name: QuotaPath User API
  phrasing_intents:
  - id: user_list
    intent: List users
    question: Which users have access to my QuotaPath account?
  phrasing_ops: 1
  slug: quotapath-user-api
artifact_total: 26
collections:
- collection_type: open
  name: QuotaPath data API
  slug: open-quotapath-data-api
- collection_type: open
  name: QuotaPath data deal API
  slug: open-quotapath-deal-api
- collection_type: open
  name: QuotaPath data path API
  slug: open-quotapath-path-api
- collection_type: open
  name: QuotaPath data payout API
  slug: open-quotapath-payout-api
- collection_type: open
  name: QuotaPath data plan API
  slug: open-quotapath-plan-api
- collection_type: open
  name: QuotaPath data team API
  slug: open-quotapath-team-api
- collection_type: open
  name: QuotaPath data user API
  slug: open-quotapath-user-api
common:
- group: other
  href: https://artifacts.apis.io/quotapath/capabilities/quotapath-capability-edges.yml
  title: QuotaPath Business Capability Map
  type: CapabilityMap
  url: capabilities/quotapath-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quotapath/agentic-access/quotapath-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quotapath-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/quotapath/security/quotapath-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quotapath-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/quotapath/security/quotapath-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quotapath-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/quotapath/authentication/quotapath-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quotapath-authentication.yml
- group: agent
  href: https://artifacts.apis.io/quotapath/mcp/quotapath-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/quotapath-mcp.yml
- group: agent
  href: https://artifacts.apis.io/quotapath/llms/quotapath-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quotapath-llms.txt
- group: other
  href: https://artifacts.apis.io/quotapath/overlays/quotapath-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/quotapath-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/quotapath/conventions/quotapath-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quotapath-conventions.yml
- group: design
  href: https://artifacts.apis.io/quotapath/data-model/quotapath-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quotapath-data-model.yml
- group: design
  href: https://artifacts.apis.io/quotapath/lifecycle/quotapath-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quotapath-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/quotapath/conformance/quotapath-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quotapath-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.quotapath.com/
- group: agent
  href: https://artifacts.apis.io/quotapath/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.quotapath.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.quotapath.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.quotapath.com/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.quotapath.com/docs/
- group: operate
  title: ''
  type: Support
  url: https://help.quotapath.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.quotapath.com/
- group: company
  title: ''
  type: Blog
  url: https://www.quotapath.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quotapath
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quotapath.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.quotapath.com/trial-start/
- group: start
  title: ''
  type: Login
  url: https://app.quotapath.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quotapath.com/site-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quotapath.com/privacy/
- group: build
  title: ''
  type: Integrations
  url: https://www.quotapath.com/integrations-hub/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.quotapath.com/en/articles/8097859-api-documentation
- group: build
  href: https://artifacts.apis.io/quotapath/packages/quotapath-packages.yml
  title: ''
  type: Packages
  url: packages/quotapath-packages.yml
- group: commercial
  href: https://artifacts.apis.io/quotapath/plans/quotapath-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quotapath-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quotapath/rate-limits/quotapath-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quotapath-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/quotapath/errors/quotapath-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quotapath-problem-types.yml
- group: commercial
  href: https://artifacts.apis.io/quotapath/terms/quotapath-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quotapath-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quotapath/privacy/quotapath-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quotapath-privacy-policy.yml
created: '2026-07-17'
description: QuotaPath is a sales commission tracking and compensation management platform that helps revenue, finance, and sales operations teams design, automate, and audit variable-pay programs. It sits as a system of record between a company's CRM, finance stack, and payroll — pulling deals from HubSpot and Salesforce, applying commission plans, quotas, and ASC 606 ledger logic, and syncing payouts to accounting and HRIS systems like QuickBooks, NetSuite, and Rippling. QuotaPath exposes a REST API (available on the Premium tier) for pushing deals, reading payouts, managing quota assignments, and building custom CRM and payroll integrations. The API uses token-based API-key authentication over https://api.quotapath.com/v1 with limit/offset pagination.
finops:
- has_sources: true
  method: derived
  name: QuotaPath Finops
  primary_unit: user
  service_category: ''
  slug: quotapath-finops
  template: false
image: https://storage.googleapis.com/quotapath-prod-app/qp_logos/logo_primary.png
layout: provider
modified: '2026-08-14'
name: QuotaPath
nav: Providers
network: true
overview: 'QuotaPath publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Data API, Deal API, Path API, and 4 more. Tagged areas include Company, Sales Commissions, Compensation Management, Sales Operations, and Revenue Operations.


  The QuotaPath catalog on APIs.io includes 1 Spectral governance ruleset.


  QuotaPath''s developer surface includes authentication, documentation, API reference, support, engineering blog, pricing, signup flow, and 28 more developer resources.'
plans:
- name: QuotaPath Plans Pricing
  plan_count: 3
  slug: quotapath-plans-pricing
- name: QuotaPath Price Estimates
  plan_count: 0
  slug: quotapath-price-estimates
random_paper: 23
rate_limits:
- limit_count: 0
  name: QuotaPath Rate Limits
  slug: quotapath-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: QuotaPath API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: quotapath-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.96
      facet: regulatory
      mean: 18.8
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.04
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 50.5
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/quotapath/quotapath-2026-08-17T081433.png
security:
- kind: authentication
  name: QuotaPath Authentication
  slug: quotapath-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: QuotaPath Domain Security
  slug: quotapath-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: QuotaPath Trust Center
  slug: quotapath-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Bulk-sync deals from an external system
  slug: quotapath-bulk-sync
  url: https://artifacts.apis.io/quotapath/skills/quotapath-bulk-sync.md
- name: Manage quota assignments and values
  slug: quotapath-manage-quotas
  url: https://artifacts.apis.io/quotapath/skills/quotapath-manage-quotas.md
- name: Push a deal and read its payout
  slug: quotapath-push-deal
  url: https://artifacts.apis.io/quotapath/skills/quotapath-push-deal.md
slug: quotapath
tags:
- Company
- Sales Commissions
- Compensation Management
- Sales Operations
- Revenue Operations
- Finance
- Payouts
- CRM Integration
- Payroll
website: https://www.quotapath.com/
---
