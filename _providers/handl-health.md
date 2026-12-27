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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://handlhealth.com/products/design
- group: commercial
  href: https://artifacts.apis.io/handl-health/plans/handl-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/handl-health-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.handlhealth.com/
- group: company
  title: ''
  type: About
  url: https://www.handlhealth.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.handlhealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.handlhealth.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.handlhealth.com/data-privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/handl-health
- group: auth
  href: https://artifacts.apis.io/handl-health/security/handl-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/handl-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://handlhealth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://handlhealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://handlhealth.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://handlhealth.com/blog
- group: other
  href: https://artifacts.apis.io/handl-health/privacy/handl-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/handl-health-privacy-policy.yml
created: '2026-07-17'
description: Handl Health is a healthcare price-transparency AI platform that turns the negotiated rates, gross charges, and cash prices unlocked by the Hospital Price Transparency and Transparency in Coverage rules into clean, usable pricing intelligence. Using proprietary AI models, Handl cleans and organizes publicly available machine-readable pricing files at scale and supplements them with claims, Medicare rates, and provider-directory data to build a holistic, validated dataset. Its products — Iris, AI-driven network analytics for benefits consultants to evaluate and compare carrier networks, and Arke, real-time cost tools that help plan members find high-value care — serve benefits consultants, carriers, third-party administrators, and employers designing alternative health plans. Handl is a Techstars- and StartUp Health-backed company. This profile was enriched by the API Evangelist pipeline; no public developer API or portal was found at the time of enrichment.
image: https://cdn.prod.website-files.com/65d3d89fbb0141c0fd9bb48d/6627fa4486ef3d26073aca99_seo_home.png
layout: provider
modified: '2026-07-19'
name: Handl Health
nav: Providers
network: true
overview: 'Handl Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Price Transparency, Health Insurance, and Analytics.


  Handl Health''s developer surface includes pricing, engineering blog, support, documentation, and 10 more developer resources.'
plans:
- name: Handl Health Plans Pricing
  plan_count: 0
  slug: handl-health-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.61
      facet: regulatory
      mean: 16.6
      score: 5.9
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.32
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/handl-health/handl-health-2026-07-25T220609.png
security:
- kind: domain-security
  name: Handl Health Domain Security
  slug: handl-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: handl-health
tags:
- Company
- Healthcare
- Price Transparency
- Health Insurance
- Analytics
- Artificial Intelligence
- Benefits
- Data
- Health Tech
- Benefits Consulting
- Software-as-a-Service
website: https://www.handlhealth.com/
---
