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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Cobee by Pluxee Agentic Access
  operation_count: 21
  slug: cobee-agentic-access
  summary_line: 21 operations · 12 acting
api_count: 1
apis:
- baseURL: https://public-api.cobee.io/api/v3
  baseurl_source: declared
  description: The Companies API from Cobee by Pluxee — 16 operation(s) for companies.
  name: Cobee by Pluxee Companies API
  phrasing_intents:
  - id: putCompaniesByCompanyIdEmployeesByEmployeeIdLimits
    intent: Set an employee's benefit limits
    question: How do I cap how much an employee spends on meal vouchers?
  - id: getCompanies
    intent: List companies
    question: Which companies are linked to my account?
  - id: postCompaniesByCompanyIdEmployees
    intent: Register an employee
    question: How do I add a new employee to my company?
  - id: getCompaniesByCompanyIdEmployees
    intent: List a company's employees
    question: Who are the employees registered in my company?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeId
    intent: Get an employee
    question: What details are stored for one employee?
  - id: deleteCompaniesByCompanyIdEmployeesByEmployeeId
    intent: Remove an employee
    question: How do I remove an employee from my company?
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeId
    intent: Update an employee
    question: How do I correct an employee's birth date or tax regime?
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdBlock
    intent: Block an employee
    question: How do I block an employee so they can't log in?
  phrasing_ops: 20
  slug: cobee-companies-api
- baseURL: https://public-api.cobee.io/api/v3
  baseurl_source: declared
  description: The Oauth API from Cobee by Pluxee — 1 operation(s) for oauth.
  name: Cobee by Pluxee OAUTH API
  phrasing_intents:
  - id: postOauthToken
    intent: Exchange client credentials for an OAuth token
    question: How do I get an access token using my client ID and secret?
  phrasing_ops: 1
  slug: cobee-oauth-api
artifact_total: 14
collections:
- collection_type: open
  name: Public Companies API
  slug: open-cobee-companies-api
- collection_type: open
  name: Public Companies Oauth API
  slug: open-cobee-oauth-api
common:
- group: commercial
  href: https://artifacts.apis.io/cobee/plans/cobee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cobee-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://cobee.io/feed/
- group: other
  href: https://artifacts.apis.io/cobee/capabilities/cobee-capability-edges.yml
  title: Cobee by Pluxee Business Capability Map
  type: CapabilityMap
  url: capabilities/cobee-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cobee/overlays/cobee-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cobee-public-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://cobee.io/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.api.cobee.io/en/get_started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.cobee.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.api.cobee.io/en/api-reference/api_introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.api.cobee.io/en/get_started
- group: company
  title: ''
  type: Blog
  url: https://cobee.io/en/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://cobee.io/en/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.cobee.io/sign-in
- group: operate
  title: ''
  type: Support
  url: https://www.pluxee.es/helpcenter/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cobee.io/en/terms-condition/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cobee.io/en/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/cobee/llms/cobee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cobee-llms.txt
- group: auth
  href: https://artifacts.apis.io/cobee/authentication/cobee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cobee-authentication.yml
- group: design
  href: https://artifacts.apis.io/cobee/conventions/cobee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cobee-conventions.yml
- group: design
  href: https://artifacts.apis.io/cobee/errors/cobee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cobee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cobee/lifecycle/cobee-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cobee-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cobee/data-model/cobee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cobee-data-model.yml
- group: start
  href: https://artifacts.apis.io/cobee/sandbox/cobee-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cobee-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/cobee/mcp/cobee-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cobee-mcp.yml
- group: design
  href: https://artifacts.apis.io/cobee/conformance/cobee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cobee-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cobee/security/cobee-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cobee-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/cobee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cobee/agentic-access/cobee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cobee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cobee/security/cobee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cobee-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cobee/terms/cobee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cobee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cobee/privacy/cobee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cobee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cobee/compliance/cobee-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cobee-compliance.yml
- group: other
  href: https://artifacts.apis.io/cobee/eligibility/cobee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cobee-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cobee/data-license/cobee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cobee-data-license.yml
created: '2026-07-17'
description: Cobee is a Madrid-based flexible employee benefits and compensation platform, acquired by Pluxee (Sodexo group) in 2024. It lets companies manage a modular multi-benefit program (meal, transport, training, health and life insurance, wellbeing and employee discounts) from a single dashboard, delivered to employees through a Cobee VISA card and mobile app. Cobee exposes a REST Public API (v3, OpenAPI 3.0.1) for HR and payroll integrations, covering companies, employees, benefit models, payroll cycles, and benefit consumptions, with OAuth 2.0 client-credentials (Auth0-issued JWT) auth and a separate staging sandbox. The Public API is currently available to Spanish customers, with credentials issued by the customer's Customer Success Manager.
finops:
- has_sources: true
  method: derived
  name: Cobee by Pluxee Finops
  primary_unit: ''
  service_category: ''
  slug: cobee-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cobee.png
layout: provider
modified: '2026-10-06'
name: Cobee by Pluxee
nav: Providers
network: true
overview: 'Cobee by Pluxee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Companies API and OAUTH API. Tagged areas include Company, Employee Benefits, Compensation, Human Resources, and Payroll.


  The Cobee by Pluxee catalog on APIs.io includes 1 Spectral governance ruleset.


  Cobee by Pluxee''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, support, authentication, and 26 more developer resources.'
plans:
- name: Cobee by Pluxee Plans Pricing
  plan_count: 3
  slug: cobee-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Cobee by Pluxee API Rules
  rule_count: 54
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 9
  slug: cobee-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 18.8
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.42
  coverage:
    artifact_dirs: 35
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 51.7
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cobee/cobee-2026-07-25T205844.png
security:
- kind: authentication
  name: Cobee by Pluxee Authentication
  slug: cobee-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Cobee by Pluxee Domain Security
  slug: cobee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cobee by Pluxee Trust Center
  slug: cobee-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Authenticate with the Cobee Public API
  slug: cobee-authenticate
  url: https://artifacts.apis.io/cobee/skills/cobee-authenticate.md
- name: Onboard and invite an employee
  slug: cobee-onboard-employee
  url: https://artifacts.apis.io/cobee/skills/cobee-onboard-employee.md
- name: Reconcile consumptions and close a payroll cycle
  slug: cobee-payroll-and-consumptions
  url: https://artifacts.apis.io/cobee/skills/cobee-payroll-and-consumptions.md
slug: cobee
tags:
- Company
- Employee Benefits
- Compensation
- Human Resources
- Payroll
- Fintech
- Spain
- Flexible Benefits
website: https://cobee.io/en/
---
