---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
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
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Securely verifies client identity and issues access tokens via OAuth 2.0 client credentials grant for authenticating requests to all G-P APIs.
  name: G-P Authentication API
  slug: g-p-authentication-api
- description: Provides capabilities for accessing and managing employee and employment data within the G-P Employer of Record (EOR) product, including international hires, employment contracts, benefits, and compli
  name: G-P EOR API
  slug: g-p-eor-api
- description: API set for accessing and managing detailed Contractor information, enabling companies to onboard, manage, and pay international contractors compliantly through the G-P platform.
  name: G-P Contractor API
  slug: g-p-contractor-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/g-p/security/g-p-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/g-p-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.globalization-partners.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.g-p.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.g-p.com/guides/quick-start
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/globalization-partners
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/g-p/
- group: company
  title: ''
  type: Blog
  url: https://www.globalization-partners.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.globalization-partners.com/g-p-api/
- group: other
  title: ''
  type: X
  url: https://x.com/GlobalEOR
- group: build
  title: ''
  type: Integrations
  url: https://www.globalization-partners.com/integrations/
- group: commercial
  href: https://artifacts.apis.io/g-p/plans/g-p-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/g-p-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/g-p/rate-limits/g-p-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/g-p-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/g-p/finops/g-p-finops.yml
  title: ''
  type: FinOps
  url: finops/g-p-finops.yml
created: '2026-06-13'
description: G-P (Globalization Partners) is the recognized leader in global employment, providing a comprehensive platform to hire, manage, and pay employees and contractors in 180+ countries without setting up local entities. Their REST APIs enable companies to automate HR workflows, manage employment contracts, benefits, payroll, and compliance across international teams through EOR (Employer of Record) and Contractor products.
finops:
- has_sources: false
  method: generated
  name: G-P Finops
  primary_unit: ''
  service_category: ''
  slug: g-p-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/g-p.png
layout: provider
modified: '2026-06-13'
name: G-P
nav: Providers
network: true
overview: 'G-P is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Authentication API, EOR API, and Contractor API. Tagged areas include Global Employment, Employer of Record, Payroll, Human Resources, and Compliance.


  G-P''s developer surface includes documentation, getting-started guide, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: G-P Plans Pricing
  plan_count: 3
  slug: g-p-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: G-P Rate Limits
  slug: g-p-rate-limits
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.32
      facet: regulatory
      mean: 18.8
      score: 3.3
      weight: 0.15
    base: 19.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 2.3
    discoverability: 78.6
    operational_transparency: 4.8
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/g-p/g-p-2026-06-20T181628.png
security:
- kind: domain-security
  name: G-P Domain Security
  slug: g-p-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: g-p
tags:
- Global Employment
- Employer of Record
- Payroll
- Human Resources
- Compliance
- Contractors
- International Hiring
website: https://www.globalization-partners.com/
---
