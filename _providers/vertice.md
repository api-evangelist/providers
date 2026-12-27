---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Vertice Cloud Cost Optimization integrates with AWS, GCP, and Azure accounts to provide cloud visibility, cost analytics, and optimization recommendations. The integration uses cross-account IAM roles
  name: Vertice Cloud Cost Optimization API
  slug: cloud-cost-optimization-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/vertice/plans/vertice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vertice-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vertice/rate-limits/vertice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vertice-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vertice/finops/vertice-finops.yml
  title: ''
  type: FinOps
  url: finops/vertice-finops.yml
- group: auth
  href: https://artifacts.apis.io/vertice/security/vertice-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vertice-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vertice/security/vertice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vertice-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/verticeone
- group: company
  title: Vertice - Intelligent Procurement Platform
  type: Website
  url: https://www.vertice.one/
- group: build
  title: Vertice Integrations
  type: Integrations
  url: https://www.vertice.one/platform/integrations
- group: operate
  title: Vertice Support Center
  type: Support
  url: https://help.vertice.one/hc/en-us/
- group: commercial
  title: Vertice Pricing
  type: Pricing
  url: https://www.vertice.one/pricing
- group: company
  title: Vertice Blog
  type: Blog
  url: https://www.vertice.one/blog
- group: company
  title: Vertice Partners
  type: Partners
  url: https://www.vertice.one/partners
- group: build
  title: Vertice GitHub Organization
  type: GitHubOrganization
  url: https://github.com/VerticeOne
- group: other
  title: Vertice AWS Terraform Module
  type: TerraformModule
  url: https://github.com/VerticeOne/terraform-aws-vertice-integration
- group: other
  title: Vertice AWS CloudFormation Templates
  type: CloudFormationTemplate
  url: https://github.com/VerticeOne/cloudformation-aws-vertice-cco-integration
- group: build
  title: Vertice Cloud Cost Optimization
  type: CloudIntegration
  url: https://www.vertice.one/platform/cloud-cost-optimization
- group: other
  title: Vertice Application
  type: Dashboard
  url: https://app.vertice.one/
created: '2026-05-03'
description: Vertice is an intelligent procurement platform built for the modern enterprise with agentic workflows, AI insights, and expert buyers that empower finance and procurement teams across 30+ countries to buy smarter and scale faster. The platform covers SaaS purchasing and contract management, cloud spend optimization (AWS, GCP, Azure), and integrates with ERPs, CLMs, ticketing platforms, communication tools, TPRM systems, and SSOs to centralize procurement workflows. Vertice processes over $30B in spend with proven 20%+ savings for customers including ARM, Blackberry, Factorial, and Santander.
finops:
- has_sources: false
  method: generated
  name: Vertice Finops
  primary_unit: request
  service_category: API
  slug: vertice-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vertice.png
layout: provider
modified: '2026-07-25'
name: Vertice
nav: Providers
network: true
overview: 'Vertice is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Cost Optimization, Contract Management, Procurement, SaaS Management, and Spend Management.


  Vertice''s developer surface includes support, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Vertice Plans Pricing
  plan_count: 3
  slug: vertice-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Vertice Rate Limits
  slug: vertice-rate-limits
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 15.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vertice/vertice-2026-10-11T194219.png
security:
- kind: domain-security
  name: Vertice Domain Security
  slug: vertice-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Vertice Trust Center
  slug: vertice-trust-center
  summary_line: SOC 2, ISO 27001
slug: vertice
tags:
- Cloud Cost Optimization
- Contract Management
- Procurement
- SaaS Management
- Spend Management
website: https://www.vertice.one/
---
