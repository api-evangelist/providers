---
access_model:
  confidence: low
  label: Free · Requires approval
  onboarding: approval
  pricing: free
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
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/sustaira/plans/sustaira-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sustaira-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sustaira/rate-limits/sustaira-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sustaira-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sustaira/finops/sustaira-finops.yml
  title: ''
  type: FinOps
  url: finops/sustaira-finops.yml
- group: auth
  href: https://artifacts.apis.io/sustaira/security/sustaira-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sustaira-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sustaira.com/
- group: other
  title: ''
  type: Platform
  url: https://www.sustaira.com/allinone-sustainability-app-platform
- group: auth
  title: ''
  type: ESGDisclosures
  url: https://www.sustaira.com/esg-disclosures-and-reporting
- group: other
  title: ''
  type: GetStarted
  url: https://www.sustaira.com/getstarted
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sustaira.com/pricing
- group: other
  title: ''
  type: Consultants
  url: https://www.sustaira.com/sustainability-esg-consultants-platform
- group: company
  title: ''
  type: Blog
  url: https://www.sustaira.com/blog
- group: company
  title: ''
  type: News
  url: https://www.sustaira.com/news
- group: operate
  title: ''
  type: Contact
  url: https://www.sustaira.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sustaira/
created: '2026-05-23'
description: Sustaira is a modular, AI-powered sustainability and ESG application platform built on a low-code architecture in partnership with Mendix. Customers use Sustaira to run carbon accounting (Scope 1, 2, and 3), ESG disclosure and reporting aligned to CSRD, CDP, PCAF, and SASB, sustainability project and KPI tracking, supply chain data collection, and industry-specific sustainability workflows across construction, finance, logistics, healthcare, and other sectors. Integration into customer systems is handled through web services and APIs on the underlying Mendix platform, plus a marketplace of 150+ sustainability accelerators. Sustaira does not publish a public, self-service developer API portal; integration access is delivered through customer enterprise contracts and partner programs.
finops:
- has_sources: false
  method: generated
  name: Sustaira Finops
  primary_unit: ''
  service_category: API
  slug: sustaira-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sustaira.png
jsonld:
- class_count: 24
  name: Sustaira Context
  property_count: 18
  slug: sustaira-context
layout: provider
modified: '2026-07-25'
name: Sustaira
nav: Providers
network: true
overview: 'Sustaira is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include ESG, Sustainability, Carbon Accounting, Low-Code, and Mendix.


  The Sustaira catalog on APIs.io includes 1 JSON-LD context.


  Sustaira''s developer surface includes pricing, engineering blog, product news, and 11 more developer resources.'
plans:
- name: Sustaira Plans Pricing
  plan_count: 1
  slug: sustaira-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Sustaira Rate Limits
  slug: sustaira-rate-limits
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 13.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sustaira/sustaira-2026-06-20T194748.png
security:
- kind: domain-security
  name: Sustaira Domain Security
  slug: sustaira-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sustaira
tags:
- ESG
- Sustainability
- Carbon Accounting
- Low-Code
- Mendix
- Disclosure
- CSRD
- Supply Chain
- KPIs
- Application
website: https://www.sustaira.com/
---
