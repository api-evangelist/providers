---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Akur8 Deploy auto-generates a real-time REST rating endpoint from a finalized pricing model built in Akur8 Rate. A customer's policy admin system or quoting engine calls the generated endpoint to scor
  name: Akur8 Deploy Rating API
  provenance: modeled
  slug: akur8-deploy-rating-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/akur8/security/akur8-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/akur8-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/akur8/security/akur8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akur8-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/akur8
- group: company
  title: ''
  type: Website
  url: https://www.akur8.com/
- group: commercial
  href: https://artifacts.apis.io/akur8/plans/akur8-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akur8-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/akur8/finops/akur8-finops.yml
  title: ''
  type: FinOps
  url: finops/akur8-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.akur8.com/blog
- group: other
  href: https://artifacts.apis.io/akur8/compliance/akur8-compliance.yml
  title: ''
  type: Attestations
  url: compliance/akur8-compliance.yml
created: '2026-07-03'
description: Akur8 is a cloud-based actuarial AI platform for P&C and life insurers, covering pricing (Data, Risk, Demand, Rate, Rate Repo, Optim, Discover), reserving, and production deployment of rating models. There is no self-serve public developer API or public API reference published on akur8.com; the platform is sold and onboarded as enterprise SaaS through a sales-led, typically two-week free pilot. The one confirmed API capability is Akur8 Deploy - once a pricing model built in Akur8 Rate is finalized, Deploy auto-generates a private, tenant-specific real-time REST rating/scoring endpoint that a customer's own policy admin or quoting system calls at quote time to return a price in milliseconds. Access to that generated endpoint is provisioned per customer within a paid contract, not published for anonymous developer signup; rating tables can also be exported in CSV, JSON, PMML, and POJO formats for offline integration.
finops:
- has_sources: true
  method: generated
  name: Akur8 Finops
  primary_unit: ''
  service_category: Insurtech / Actuarial Software
  slug: akur8-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/akur8.png
layout: provider
modified: '2026-07-03'
name: Akur8
nav: Providers
network: true
overview: 'Akur8 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Insurtech, Actuarial, Pricing, and GLM.


  Akur8''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: Akur8 Plans Pricing
  plan_count: 2
  slug: akur8-plans-pricing
random_paper: 11
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 16.6
      score: 6.2
      weight: 0.15
    base: 11.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/akur8/akur8-2026-07-25T195528.png
security:
- kind: domain-security
  name: Akur8 Domain Security
  slug: akur8-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Akur8 Trust Center
  slug: akur8-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, FedRAMP, GDPR
slug: akur8
tags:
- Insurance
- Insurtech
- Actuarial
- Pricing
- GLM
- Rating Engine
website: https://www.akur8.com/
---
