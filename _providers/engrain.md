---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
api_count: 1
apis:
- description: Engrain developer API hub as described on the API & Developers page. No machine‑readable contract was found.
  name: Engrain API
  slug: engrain-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.engrain.com/
- group: other
  href: https://artifacts.apis.io/engrain/hosts/engrain-hosts.yml
  title: ''
  type: Hosts
  url: hosts/engrain-hosts.yml
- group: other
  href: https://artifacts.apis.io/engrain/vendors/engrain-vendors.yml
  title: ''
  type: Vendors
  url: vendors/engrain-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.engrain.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.engrain.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.engrain.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.engrain.com/sightmap/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.engrain.com/resources/news
- group: other
  title: ''
  type: Leadership
  url: https://www.engrain.com/company/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.engrain.com/resources/whats-new
- group: auth
  href: https://artifacts.apis.io/engrain/security/engrain-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/engrain-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/engrain/security/engrain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/engrain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.engrain.com
coverage:
  checked: '2026-12-01'
  detail: Developer portal page is a JavaScript‑rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.engrain.com/partners/api-developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Engrain provides geospatial mapping and data intelligence solutions for multifamily property management. Their products, including SightMap, TouchTour, and Asset Intelligence, enable real‑time unit availability, interactive renter engagement, and advanced analytics for owners and managers of millions of apartment units. Engrain powers integrations with platforms like Microsoft Power BI and offers APIs for developers to embed mapping, leasing, and asset‑management capabilities into custom applications.
image: https://cdn.prod.website-files.com/6512f5b8371ba79cd9aa688a/6539e158ba2ac6aed6a71025_Engrain_PropTech-Mapping_Open-graph.jpg
layout: provider
modified: '2026-12-01'
name: Engrain
nav: Providers
network: true
overview: 'Engrain is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Property Management, Geospatial Mapping, and Software-as-a-Service.


  Engrain''s developer surface includes support, pricing, changelog, and 10 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.53
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 14.3
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Engrain Domain Security
  slug: engrain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Engrain Trust Center
  slug: engrain-trust-center
  summary_line: SOC 2
slug: engrain
tags:
- Real Estate
- Property Management
- Geospatial Mapping
- Software-as-a-Service
website: https://www.engrain.com
---
