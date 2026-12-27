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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Global Apex service classes for automating revenue recognition to ASC 606 and IFRS 15. RevenueContractService creates and updates revenue contracts, generates performance obligations, allocates revenu
  name: Certinia Revenue Management API
  slug: certinia-revenue-management-api
- description: 'Global Apex service classes for subscription and usage billing. BillingService, BillingDocumentsService, BillingSchedulesService, and ContractsService generate billing documents and schedules, manage '
  name: Certinia Billing Central API
  slug: certinia-billing-central-api
- description: Domain-oriented Apex service classes for Professional Services Automation - projects, resource requests and assignments, milestones, timecards, expenses, and billing events. Runs against PSA managed-p
  name: Certinia Professional Services Automation (PSA) API
  slug: certinia-psa-api
- description: Certinia Accounting Apex API (namespace prefix CODAAPI) for core financials - sales and purchase invoices, credit notes, journals, cash entries, and general-ledger transactions - against the Accountin
  name: Certinia Accounting (ERP) API
  slug: certinia-accounting-api
- description: Certinia Supply Chain Management Apex API (FFAAPI) for inventory, sales and purchase orders, and fulfillment against SCM managed-package objects. Invoked as Apex within a Salesforce org; endpoints mod
  name: Certinia Supply Chain Management (SCM) API
  slug: certinia-scm-api
- description: Certinia Services CPQ Apex API for configuring, pricing, and quoting services engagements and estimates that feed PSA projects. Invoked as Apex within a Salesforce org against Services CPQ managed-pac
  name: Certinia Services CPQ API
  slug: certinia-services-cpq-api
artifact_total: 11
common:
- group: company
  title: ''
  type: Blog
  url: https://www.certinia.com/blog/
- group: auth
  href: https://artifacts.apis.io/certinia/security/certinia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/certinia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/certinia/authentication/certinia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/certinia-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/certinia
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/certinia
- group: company
  title: ''
  type: Website
  url: https://www.certinia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.certinia.com/
- group: commercial
  href: https://artifacts.apis.io/certinia/plans/certinia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/certinia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/certinia/rate-limits/certinia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/certinia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/certinia/finops/certinia-finops.yml
  title: ''
  type: FinOps
  url: finops/certinia-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/certinia/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/certinia/debug-log-analyzer-mcp
created: '2026-07-11'
description: Certinia (formerly FinancialForce) is a Salesforce-native ERP, Professional Services Automation (PSA), and revenue-management suite delivered as managed packages that run inside a customer's Salesforce org. Its programmatic surface is not a standalone public REST product; it is a set of global Apex service classes (and legacy SOAP APIs) - Revenue Management, Billing Central, PSA, Accounting/ERP, Supply Chain, and Services CPQ - invoked on the Salesforce platform against Certinia managed-package objects. Certinia automates revenue recognition to ASC 606 and IFRS 15, subscription billing, project and resource management, and accounting. Access is gated - it requires a provisioned Salesforce org with the relevant Certinia managed package installed and the appropriate permission set or profile assigned. The endpoints documented here are modeled from Certinia's public Apex API developer references; they are not called against a public, unauthenticated HTTP base URL.
finops:
- has_sources: true
  method: generated
  name: Certinia Finops
  primary_unit: ''
  service_category: ERP and Professional Services Automation
  slug: certinia-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/certinia.png
layout: provider
modified: '2026-10-06'
name: Certinia
nav: Providers
network: true
overview: 'Certinia is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Revenue Recognition, ASC 606, ERP, Professional Services Automation, and PSA.


  Certinia''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Certinia Plans Pricing
  plan_count: 5
  slug: certinia-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Certinia Rate Limits
  slug: certinia-rate-limits
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 15.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.3
  coverage:
    artifact_dirs: 10
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 69.6
    operational_transparency: 11.9
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/certinia/certinia-2026-07-25T205017.png
security:
- kind: authentication
  name: Certinia Authentication
  slug: certinia-authentication
  summary_line: oauth2/session · 3 schemes
- kind: domain-security
  name: Certinia Domain Security
  slug: certinia-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: certinia
tags:
- Revenue Recognition
- ASC 606
- ERP
- Professional Services Automation
- PSA
- Billing
- Accounting
- Salesforce
- Financial Force
- Finance
website: https://www.certinia.com/
---
