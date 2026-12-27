---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Worksome public GraphQL API — a single POST endpoint at https://api.worksome.com/graphql exposing 87 queries and 113 mutations across 496 types. Covers hires and contracts, jobs and candidates, pr
  name: Worksome GraphQL API
  slug: graphql
- description: Worksome outbound webhooks deliver real-time notifications for 17 event types across hires and contracts, the talent pool, payment requests and invoicing. Each delivery is an HTTP POST with a JSON bod
  name: Worksome Webhooks
  slug: webhooks
artifact_total: 13
asyncapis:
- description: ''
  name: Worksome Webhooks
  slug: worksome-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/worksome/security/worksome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worksome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.worksome.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.worksome.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.worksome.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.worksome.com/graphql/reference/queries/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.worksome.com/graphql/
- group: auth
  href: https://artifacts.apis.io/worksome/authentication/worksome-authentication.yml
  title: ''
  type: Authentication
  url: authentication/worksome-authentication.yml
- group: operate
  title: ''
  type: Support
  url: https://docs.worksome.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.worksome.dk/en
- group: company
  title: ''
  type: Blog
  url: https://www.worksome.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/worksome
- group: commercial
  title: ''
  type: Pricing
  url: https://www.worksome.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.worksome.com/demo
- group: start
  title: ''
  type: Login
  url: https://use.worksome.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.worksome.com/service-specific-terms/api-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.worksome.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.worksome.com/
- group: operate
  href: https://artifacts.apis.io/worksome/changelog/worksome-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/worksome-changelog.yml
- group: operate
  href: https://artifacts.apis.io/worksome/lifecycle/worksome-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/worksome-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/worksome/lifecycle/worksome-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/worksome-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/worksome/conventions/worksome-conventions.yml
  title: ''
  type: Conventions
  url: conventions/worksome-conventions.yml
- group: design
  href: https://artifacts.apis.io/worksome/conventions/worksome-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/worksome-conventions.yml
- group: design
  href: https://artifacts.apis.io/worksome/errors/worksome-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/worksome-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/worksome/rate-limits/worksome-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/worksome-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/worksome/plans/worksome-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/worksome-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/worksome/packages/worksome-packages.yml
  title: ''
  type: Packages
  url: packages/worksome-packages.yml
- group: build
  href: https://artifacts.apis.io/worksome/packages/worksome-packages.yml
  title: ''
  type: SDKs
  url: packages/worksome-packages.yml
- group: build
  href: https://artifacts.apis.io/worksome/cli/worksome-cli.yml
  title: ''
  type: CLI
  url: cli/worksome-cli.yml
- group: start
  href: https://artifacts.apis.io/worksome/sandbox/worksome-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/worksome-sandbox.yml
- group: design
  href: https://artifacts.apis.io/worksome/conformance/worksome-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worksome-conformance.yml
- group: design
  href: https://artifacts.apis.io/worksome/data-model/worksome-data-model.yml
  title: ''
  type: DataModel
  url: data-model/worksome-data-model.yml
- group: docs
  href: https://artifacts.apis.io/worksome/json-schema/worksome-timesheet-registration.json
  title: ''
  type: JSONSchema
  url: json-schema/worksome-timesheet-registration.json
- group: agent
  href: https://artifacts.apis.io/worksome/llms/worksome-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/worksome-llms.txt
- group: agent
  href: https://artifacts.apis.io/worksome/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/worksome/mcp/worksome-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/worksome-mcp.yml
- group: design
  href: https://artifacts.apis.io/worksome/asyncapi/worksome-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/worksome-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/worksome/graphql/worksome.graphql
  title: ''
  type: GraphQL
  url: graphql/worksome.graphql
- group: company
  title: ''
  type: BlogRSS
  url: https://www.worksome.com/blog/rss.xml
created: '2026-09-04'
description: Worksome is a Copenhagen-headquartered external workforce platform (Freelancer Management System) used by enterprise and mid-market teams to source, contract, classify, and pay contingent workers across 150+ countries. It ships a public GraphQL API at api.worksome.com/graphql covering hires, contracts, jobs, candidates, projects, timesheets, payment requests, invoices, compliance gates and worker classification, alongside 17 HMAC-signed webhook events, an official PHP SDK, a Go CLI with 170+ operations, a Zapier app, and an early-access MCP server for AI agents.
finops:
- has_sources: true
  method: derived
  name: Worksome Finops
  primary_unit: ''
  service_category: ''
  slug: worksome-finops
  template: true
image: https://cdn.prod.website-files.com/60a21be3147bde7a6ece004d/60e44e338953920e5aafcd66_Worksome%20Webclip.png
json_schemas:
- name: Worksome Timesheet Registration
  property_count: 0
  slug: worksome-timesheet-registration
layout: provider
modified: '2026-09-04'
name: Worksome
nav: Providers
network: true
overview: 'Worksome is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Freelancer Management System, Contingent Workforce, Human Resources, and Staffing.


  The Worksome catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Worksome''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: Worksome Plans Pricing
  plan_count: 1
  slug: worksome-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Worksome Rate Limits
  slug: worksome-rate-limits
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 53.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.15
  coverage:
    artifact_dirs: 29
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 4.5
    contract_quality: 46.9
    developer_ergonomics: 80.8
    discoverability: 73.2
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 53.1
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/worksome/worksome-2026-10-11T194451.png
security:
- kind: authentication
  name: Worksome Authentication
  slug: worksome-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Worksome Domain Security
  slug: worksome-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: worksome-audit-hires-and-compliance
  slug: worksome-audit-hires-and-compliance
  url: https://artifacts.apis.io/worksome/skills/worksome-audit-hires-and-compliance.md
- name: worksome-consume-webhooks
  slug: worksome-consume-webhooks
  url: https://artifacts.apis.io/worksome/skills/worksome-consume-webhooks.md
- name: worksome-create-and-track-a-hire
  slug: worksome-create-and-track-a-hire
  url: https://artifacts.apis.io/worksome/skills/worksome-create-and-track-a-hire.md
- name: worksome-push-external-timesheets
  slug: worksome-push-external-timesheets
  url: https://artifacts.apis.io/worksome/skills/worksome-push-external-timesheets.md
slug: worksome
tags:
- Company
- Freelancer Management System
- Contingent Workforce
- Human Resources
- Staffing
- Workforce Compliance
- Payments
- GraphQL
- Webhook
- Denmark
website: https://www.worksome.com/
---
