---
access_model:
  confidence: high
  label: Free test key (100/day, 10/min, no card); Builder $49/mo; Pro $199/mo; keyless status + Hiring Cost Atlas
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - https://leadchangegroup.com/data/api/
  - https://leadchangegroup.com/data/api/reference/
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: LeadChange Group Agentic Access
  operation_count: 17
  slug: leadchangegroup-com-agentic-access
  summary_line: 17 operations
api_count: 2
apis:
- baseURL: https://leadchangegroup.com/api/hiring-cost-atlas/v1
  baseurl_source: declared
  description: Open data, CC BY 4.0, no key.
  name: LeadChange Group Atlas API
  slug: leadchangegroup-com-atlas-api
- baseURL: https://leadchangegroup.com/api/compliance/v1
  baseurl_source: declared
  description: 'The data: JSON or CSV, with filters.'
  name: LeadChange Group Datasets API
  slug: leadchangegroup-com-datasets-api
- baseURL: https://leadchangegroup.com/api/compliance/v1
  baseurl_source: declared
  description: What the API serves, its status and your usage.
  name: LeadChange Group Service API
  slug: leadchangegroup-com-service-api
artifact_total: 26
asyncapis:
- description: ''
  name: Leadchangegroup Com Webhooks
  slug: leadchangegroup-com-webhooks
common:
- group: other
  title: ''
  type: Leadership
  url: https://leadchangegroup.com/leadership/
- group: agent
  href: https://artifacts.apis.io/leadchangegroup-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://leadchangegroup.com/data/api/changelog/
- group: design
  href: https://artifacts.apis.io/leadchangegroup-com/lifecycle/leadchangegroup-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leadchangegroup-com-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/leadchangegroup-com/overlays/leadchangegroup-com-compliance-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leadchangegroup-com-compliance-data-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/leadchangegroup-com/agentic-access/leadchangegroup-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leadchangegroup-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/leadchangegroup-com/rate-limits/leadchangegroup-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leadchangegroup-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/leadchangegroup-com/plans/leadchangegroup-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadchangegroup-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leadchangegroup-com/conventions/leadchangegroup-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leadchangegroup-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/leadchangegroup-com/sandbox/leadchangegroup-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/leadchangegroup-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/leadchangegroup-com/errors/leadchangegroup-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leadchangegroup-com-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/leadchangegroup-com/authentication/leadchangegroup-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadchangegroup-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/leadchangegroup-com/rules/leadchangegroup-com-rules.yml
  title: ''
  type: Spectral
  url: rules/leadchangegroup-com-rules.yml
- group: design
  href: https://artifacts.apis.io/leadchangegroup-com/json-ld/leadchangegroup-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadchangegroup-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadchangegroup-com/vocabulary/leadchangegroup-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadchangegroup-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/leadchangegroup-com/asyncapi/leadchangegroup-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/leadchangegroup-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/leadchangegroup-com/data-model/leadchangegroup-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadchangegroup-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/leadchangegroup-com/changelog/leadchangegroup-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/leadchangegroup-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://leadchangegroup.com/security/
- group: design
  href: https://artifacts.apis.io/leadchangegroup-com/conformance/leadchangegroup-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadchangegroup-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadchangegroup-com/llms/leadchangegroup-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadchangegroup-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/leadchangegroup-com/well-known/leadchangegroup-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leadchangegroup-com-security.txt
- group: agent
  href: https://artifacts.apis.io/leadchangegroup-com/well-known/leadchangegroup-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadchangegroup-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadchangegroup-com/hosts/leadchangegroup-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/leadchangegroup-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadchangegroup-com/vendors/leadchangegroup-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/leadchangegroup-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://leadchangegroup.com/data/api/webhooks/
- group: operate
  title: ''
  type: ChangeLog
  url: https://leadchangegroup.com/data/api/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://leadchangegroup.com/data/api/
- group: auth
  href: https://artifacts.apis.io/leadchangegroup-com/security/leadchangegroup-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/leadchangegroup-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/leadchangegroup-com/security/leadchangegroup-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadchangegroup-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadchangegroup.com/
- group: docs
  title: ''
  type: Documentation
  url: https://leadchangegroup.com/data/api/reference/
- group: docs
  title: ''
  type: APIReference
  url: https://leadchangegroup.com/data/api/reference/
- group: auth
  title: ''
  type: Authentication
  url: https://leadchangegroup.com/data/api/reference/#auth
- group: commercial
  title: ''
  type: Pricing
  url: https://leadchangegroup.com/data/api/#limits
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadchangegroup.com/legal/data-services-terms/
- group: build
  title: ''
  type: Postman
  url: https://github.com/onyx-digital-holdings/us-payroll-compliance-data/tree/main/postman
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/onyx-digital-holdings/us-payroll-compliance-data
- group: operate
  title: ''
  type: StatusPage
  url: https://leadchangegroup.com/data/api/status/
- group: operate
  title: ''
  type: ChangeLog
  url: https://leadchangegroup.com/api/hiring-cost-atlas/v1/changes/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leadchangegroup.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadchangegroup.com/terms/
- group: start
  title: ''
  type: SignUp
  url: https://leadchangegroup.com/data/api/#key
- group: operate
  title: ''
  type: Support
  url: https://leadchangegroup.com/contact/
- group: company
  title: ''
  type: Newsroom
  url: https://leadchangegroup.com/press/
- group: commercial
  title: ''
  type: License
  url: https://leadchangegroup.com/data/api/license/
- group: other
  title: ''
  type: APICatalog
  url: https://leadchangegroup.com/.well-known/api-catalog
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://leadchangegroup.com/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://leadchangegroup.com/privacy/#do-not-sell-or-share
- group: other
  title: ''
  type: Subprocessors
  url: https://leadchangegroup.com/privacy/
created: '2026-12-09'
description: 'LeadChange Group is a US HR and payroll software comparison site that also publishes sourced payroll compliance data: federal, state and city minimum wages including tipped wages, state payroll tax parameters (SUI, FUTA), paid-leave rates, the payroll calendar and official rule changes. The data is served through the keyed Compliance Data API (free test key, Builder and Pro plans) and the open, keyless Hiring Cost Atlas API under CC BY 4.0, with values carrying their official source and the day they were last checked.'
image: https://leadchangegroup.com/brand/og-default.png
json_schemas:
- name: Answer
  property_count: 10
  slug: leadchangegroup-com-answer
- name: CalendarRow
  property_count: 12
  slug: leadchangegroup-com-calendar-row
- name: Calendar
  property_count: 8
  slug: leadchangegroup-com-calendar
- name: ChangeRow
  property_count: 24
  slug: leadchangegroup-com-change-row
- name: Changes
  property_count: 8
  slug: leadchangegroup-com-changes
- name: Index
  property_count: 8
  slug: leadchangegroup-com-index
- name: State
  property_count: 3
  slug: leadchangegroup-com-state
- name: States
  property_count: 5
  slug: leadchangegroup-com-states
- name: Tracker
  property_count: 7
  slug: leadchangegroup-com-tracker
- name: Usage
  property_count: 6
  slug: leadchangegroup-com-usage
- name: ValueRow
  property_count: 19
  slug: leadchangegroup-com-value-row
jsonld:
- class_count: 22
  name: Leadchangegroup Com Context
  property_count: 92
  slug: leadchangegroup-com-context
layout: provider
modified: '2026-12-24'
name: LeadChange Group
nav: Providers
network: true
overview: 'LeadChange Group publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Atlas API, Datasets API, and Service API. Tagged areas include Company, US Compliance, Payroll, Minimum Wage, and Data API.


  The LeadChange Group catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LeadChange Group''s developer surface includes sandbox, authentication, changelog, getting-started guide, documentation, API reference, pricing, and 43 more developer resources.'
plans:
- name: LeadChange Group Plans Pricing
  plan_count: 4
  slug: leadchangegroup-com-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: LeadChange Group Rate Limits
  slug: leadchangegroup-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: LeadChange Group API Rules
  rule_count: 66
  severity_counts:
    error: 58
    hint: 0
    info: 4
    warn: 4
  slug: leadchangegroup-com-rules
score:
  band: exemplar
  composite: 70.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 18.8
      score: 45.4
      weight: 0.15
    base: 66.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.81
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 41.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 75.2
    developer_ergonomics: 57.6
    discoverability: 87.5
    operational_transparency: 85.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 45.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: LeadChange Group Authentication
  slug: leadchangegroup-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: LeadChange Group Domain Security
  slug: leadchangegroup-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LeadChange Group Vulnerability Disclosure
  slug: leadchangegroup-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: leadchangegroup-daily-sync
  slug: leadchangegroup-daily-sync
  url: https://artifacts.apis.io/leadchangegroup-com/skills/leadchangegroup-daily-sync.md
- name: leadchangegroup-open-atlas
  slug: leadchangegroup-open-atlas
  url: https://artifacts.apis.io/leadchangegroup-com/skills/leadchangegroup-open-atlas.md
- name: leadchangegroup-value-on-date
  slug: leadchangegroup-value-on-date
  url: https://artifacts.apis.io/leadchangegroup-com/skills/leadchangegroup-value-on-date.md
slug: leadchangegroup-com
tags:
- Company
- US Compliance
- Payroll
- Minimum Wage
- Data API
website: https://leadchangegroup.com/
---
