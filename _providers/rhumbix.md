---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://async-api.rhumbix.com
  baseurl_source: declared
  description: Export Data from Rhumbix
  name: Rhumbix Batch Export API
  slug: rhumbix-batch-export-api
- baseURL: https://async-api.rhumbix.com
  baseurl_source: declared
  description: Import Data into Rhumbix
  name: Rhumbix Batch Import API
  slug: rhumbix-batch-import-api
- baseURL: https://async-api.rhumbix.com
  baseurl_source: declared
  description: Returns appropriate headers to enable CORS for cross-domain API requests
  name: Rhumbix CORS API
  slug: rhumbix-cors-api
artifact_total: 13
collections:
- collection_type: open
  name: Rhumbix Public Batch Export API
  slug: open-rhumbix-batch-export-api
- collection_type: open
  name: Rhumbix Public Batch Export Batch Import API
  slug: open-rhumbix-batch-import-api
- collection_type: open
  name: Rhumbix Public Batch Export CORS API
  slug: open-rhumbix-cors-api
common:
- group: commercial
  href: https://artifacts.apis.io/rhumbix/plans/rhumbix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rhumbix-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rhumbix/skills/rhumbix-export-workshifts.md
  title: ''
  type: AgentSkill
  url: skills/rhumbix-export-workshifts.md
- group: agent
  href: https://artifacts.apis.io/rhumbix/mcp/rhumbix-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rhumbix-mcp.yml
- group: other
  href: https://artifacts.apis.io/rhumbix/overlays/rhumbix-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rhumbix-public-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.rhumbix.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rhumbix.github.io/docs.rhumbix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rhumbix.github.io/docs.rhumbix.com/
- group: docs
  title: ''
  type: APIReference
  url: https://rhumbix.github.io/docs.rhumbix.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.rhumbix.com/solutions/integrations
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/rhumbix-helpcenter
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.rhumbix.com/resources/support
- group: company
  title: ''
  type: Blog
  url: https://www.rhumbix.com/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rhumbix
- group: operate
  title: ''
  type: StatusPage
  url: http://status.rhumbix.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rhumbix.com/pricing
- group: start
  title: ''
  type: Login
  url: https://platform.rhumbix.com/rhumbix/login/
- group: start
  title: ''
  type: SignUp
  url: https://go.rhumbix.com/scheduledemo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rhumbix.com/service_terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rhumbix.com/privacy
- group: auth
  href: https://artifacts.apis.io/rhumbix/security/rhumbix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rhumbix-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rhumbix/terms/rhumbix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rhumbix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rhumbix/privacy/rhumbix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rhumbix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rhumbix/eligibility/rhumbix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rhumbix-eligibility.yml
created: '2026-07-17'
description: Rhumbix is a field-first workforce management platform for construction that consolidates timekeeping, production tracking, time & materials, change orders, daily field reports, and custom forms into real-time visibility on labor and job costs for trade contractors and general contractors. Rhumbix publishes a REST Public API (Swagger 2.0, x-api-key auth) for batch import of employees and projects and batch export of workshift/timecard data, enabling bidirectional flow between the field and ERP/accounting and project-management systems (Sage, Oracle, SAP, QuickBooks, Viewpoint, CMiC, Procore, Autodesk Construction Cloud). Autodesk has signed a definitive agreement to acquire Rhumbix.
finops:
- has_sources: true
  method: derived
  name: Rhumbix Finops
  primary_unit: ''
  service_category: ''
  slug: rhumbix-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rhumbix.png
layout: provider
modified: '2026-07-21'
name: Rhumbix
nav: Providers
network: true
overview: 'Rhumbix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Batch Export API, Batch Import API, and CORS API. Tagged areas include Company, Application, Construction, Construction Technology, and Workforce Management.


  The Rhumbix catalog on APIs.io includes 1 Spectral governance ruleset.


  Rhumbix''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Rhumbix Plans Pricing
  plan_count: 4
  slug: rhumbix-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Rhumbix API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 2
  slug: rhumbix-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 18.8
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.2
  coverage:
    artifact_dirs: 29
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 54.7
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 47.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rhumbix/rhumbix-2026-09-02T153759.png
security:
- kind: authentication
  name: Rhumbix Authentication
  slug: rhumbix-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Rhumbix Domain Security
  slug: rhumbix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Export workshift/timecard data from Rhumbix
  slug: rhumbix-export-workshifts
  url: https://artifacts.apis.io/rhumbix/skills/rhumbix-export-workshifts.md
- name: Import employees into Rhumbix
  slug: rhumbix-import-employees
  url: https://artifacts.apis.io/rhumbix/skills/rhumbix-import-employees.md
slug: rhumbix
tags:
- Company
- Application
- Construction
- Construction Technology
- Workforce Management
- Timekeeping
- Payroll
- Field Data Collection
- Project Management
- Job Costing
- Integration
- REST API
website: https://www.rhumbix.com
---
