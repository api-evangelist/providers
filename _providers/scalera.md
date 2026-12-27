---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/scalera/plans/scalera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scalera-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/scalera/security/scalera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scalera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scalera.ai/en
- group: commercial
  title: ''
  type: Pricing
  url: https://www.scalera.ai/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scalera.ai/en/privacy
- group: operate
  title: FAQ
  type: Support
  url: https://www.scalera.ai/en/faq
- group: other
  href: https://artifacts.apis.io/scalera/privacy/scalera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scalera-privacy-policy.yml
created: '2026-07-17'
description: Scalera AG is a Swiss construction-technology company building an AI platform that automates the tender and quotation process for the construction industry across the DACH region (Germany, Austria, Switzerland). Its product-matching engine extracts positions from tender documents (PDF, GAEB, Excel/CSV, XML, email) and matches them against supplier product catalogs, while its supplier-matching tools help contractors identify relevant manufacturers and send structured inquiries. Scalera integrates with ERP, CRM, and PIM systems and serves 200+ manufacturers, processors, and traders. Backed by Speedinvest, it positions itself as one of Europe's most funded construction-tech startups. This profile documents the company's public web surface; no public developer API is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scalera.png
layout: provider
modified: '2026-07-21'
name: Scalera
nav: Providers
network: true
overview: 'Scalera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Construction Technology, Artificial Intelligence, and Tenders.


  Scalera''s developer surface includes pricing, support, and 5 more developer resources.'
plans:
- name: Scalera Plans Pricing
  plan_count: 5
  slug: scalera-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 15.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.85
  coverage:
    artifact_dirs: 5
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scalera/scalera-2026-09-02T154515.png
security:
- kind: domain-security
  name: Scalera Domain Security
  slug: scalera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scalera
tags:
- Company
- Construction
- Construction Technology
- Artificial Intelligence
- Tenders
- Procurement
- Product Matching
- Software-as-a-Service
website: https://www.scalera.ai/en
---
