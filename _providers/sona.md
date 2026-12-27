---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/sona/plans/sona-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sona-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sona.ai/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.sona.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sona.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.sona.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sona.ai/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.sona.ai/products/integrations
- group: auth
  href: https://artifacts.apis.io/sona/security/sona-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sona-domain-security.yml
- group: other
  href: https://artifacts.apis.io/sona/privacy/sona-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sona-privacy-policy.yml
created: '2026-07-17'
description: Sona is an AI-powered workforce management platform for large, multi-site organizations in hospitality, hotels, care, retail, and logistics. It unifies labor demand forecasting, autonomous staff scheduling, core HR (onboarding, absence, training), and payroll automation, with a Raffy AI assistant that guides manager decisions plus real-time analytics across locations. Sona ships 95+ pre-built integrations (ATS, POS, LMS, tipping, earned-wage-access, and care-planning systems) and advertises a private API for building bespoke integrations, though it publishes no public developer portal, API reference, or OpenAPI at this time. Added to the API Evangelist network as a VC-portfolio lead (Northzone, Polychain, Speedinvest) and enriched via the local pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sona.png
layout: provider
modified: '2026-10-06'
name: Sona
nav: Providers
network: true
overview: 'Sona is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workforce Management, Human Resources, Scheduling, and Payroll.


  Sona''s developer surface includes pricing, engineering blog, and 7 more developer resources.'
plans:
- name: Sona Plans Pricing
  plan_count: 0
  slug: sona-plans-pricing
random_paper: 33
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.92
      facet: regulatory
      mean: 18.8
      score: 6.0
      weight: 0.15
    base: 9.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sona/sona-2026-09-02T160200.png
security:
- kind: domain-security
  name: Sona Domain Security
  slug: sona-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sona
tags:
- Company
- Workforce Management
- Human Resources
- Scheduling
- Payroll
- Artificial Intelligence
- Enterprise
website: https://www.sona.ai
---
