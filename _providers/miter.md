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
    mcp_server: verified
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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Miter exposes a REST API used to build custom integrations between the Miter HCM platform and construction ERPs, accounting, and workforce systems — syncing projects, cost codes, accounts, employees, '
  name: Miter REST API
  slug: miter-rest-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/miter/security/miter-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/miter-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/miter/security/miter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/miter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.miter.com/
- group: operate
  title: ''
  type: Support
  url: https://support.miter.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.miter.com/
- group: design
  href: https://artifacts.apis.io/miter/lifecycle/miter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/miter-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/miter/llms/miter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/miter-llms.txt
- group: auth
  title: ''
  type: Compliance
  url: https://www.miter.com/compliance/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.miter.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.miter.com/terms-of-service
- group: start
  title: ''
  type: Login
  url: https://dashboard.miter.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.miter.com/resources/
- group: commercial
  href: https://artifacts.apis.io/miter/terms/miter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/miter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/miter/privacy/miter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/miter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/miter/compliance/miter-compliance.yml
  title: ''
  type: Attestations
  url: compliance/miter-compliance.yml
- group: other
  href: https://artifacts.apis.io/miter/eligibility/miter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/miter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/miter/ai-preferences/miter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/miter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/miter/data-license/miter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/miter-data-license.yml
created: '2026-07-17'
description: Miter is a Human Capital Management (HCM) platform purpose-built for construction contractors, consolidating payroll, HR, benefits, field operations, and expense management into a single connected system. Its construction payroll automates prevailing-wage, certified-payroll, and union compliance, multi-state tax handling, and fully-burdened job-cost tracking in real time, while its HRIS covers recruiting, benefits, performance, and learning. Field Operations adds time tracking, scheduling, daily reports, production tracking, and safety, and Expense Management handles reimbursements, per diems, and corporate cards. Miter connects to construction ERPs and accounting systems (Sage Intacct, NetSuite, Acumatica, QuickBooks, Procore, Viewpoint, and more) through off-the-shelf integrations or a custom REST API. Backed by Bessemer Venture Partners.
image: https://www.miter.com/wp-content/uploads/2025/03/OpenGraph-Homepage.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.miter.com over HTTP.
  name: Miter MCP Server
  slug: miter
modified: '2026-07-20'
name: Miter
nav: Providers
network: true
overview: 'Miter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vertical Software, Construction, Payroll, and HCM.


  Miter''s developer surface includes support, engineering blog, and 16 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 18.8
      score: 15.4
      weight: 0.15
    base: 21.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.23
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 21.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/miter/miter-2026-08-07T183806.png
security:
- kind: domain-security
  name: Miter Domain Security
  slug: miter-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Miter Trust Center
  slug: miter-trust-center
  summary_line: SOC 2 Type II
slug: miter
tags:
- Company
- Vertical Software
- Construction
- Payroll
- HCM
- Human Resources
- Field Operations
- Expense Management
- Workforce Management
- Fintech
website: https://www.miter.com/
---
