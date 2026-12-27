---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- description: The Ethan Allen Interiors API provides access to platform services and data for enterprise integration and automation.
  name: Ethan Allen Interiors API
  slug: ethan-allen-interiors-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/ethan-allen-interiors/hosts/ethan-allen-interiors-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ethan-allen-interiors-hosts.yml
- group: other
  href: https://artifacts.apis.io/ethan-allen-interiors/vendors/ethan-allen-interiors-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ethan-allen-interiors-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ethanallen.com/en_US/privacy-policy.html
- group: start
  title: ''
  type: Login
  url: https://www.ethanallen.com/en_US/login
- group: commercial
  href: https://artifacts.apis.io/ethan-allen-interiors/plans/ethan-allen-interiors-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ethan-allen-interiors-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ethan-allen-interiors/rate-limits/ethan-allen-interiors-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ethan-allen-interiors-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ethan-allen-interiors/finops/ethan-allen-interiors-finops.yml
  title: ''
  type: FinOps
  url: finops/ethan-allen-interiors-finops.yml
- group: auth
  href: https://artifacts.apis.io/ethan-allen-interiors/security/ethan-allen-interiors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ethan-allen-interiors-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ethan-allen
- group: company
  title: ''
  type: Website
  url: https://www.ethanallen.com
coverage:
  checked: '2026-12-06'
  detail: Developer portal https://developer.ethanallen.com is unreachable, providing no machine‑readable documentation.
  evidence:
  - status: unreachable
    url: https://developer.ethanallen.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-04-19'
description: Ethan Allen Interiors is a leading American furniture and interior design company, part of the Fortune 1000. It offers a wide range of custom and ready‑made home furnishings, décor, and design services through a network of retail stores and online channels. The Ethan Allen Interiors API enables partners and enterprise customers to programmatically access product catalogs, inventory data, order management, store locations, and design tools, facilitating integration with e‑commerce platforms, ERP systems, and third‑party applications. The API supports querying collections, retrieving detailed item specifications, and managing transactions securely, helping businesses streamline their workflows and enhance the customer experience.
finops:
- has_sources: true
  method: generated
  name: Ethan Allen Interiors Finops
  primary_unit: ''
  service_category: Retail / Furniture
  slug: ethan-allen-interiors-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ethan-allen-interiors.png
layout: provider
modified: '2026-04-19'
name: Ethan Allen Interiors
nav: Providers
network: true
overview: Ethan Allen Interiors is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Furniture, Home Design, Retail, Home Decor, and Interior Design.
plans:
- name: Ethan Allen Interiors Plans Pricing
  plan_count: 1
  slug: ethan-allen-interiors-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Ethan Allen Interiors Rate Limits
  slug: ethan-allen-interiors-rate-limits
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 19.5
      score: 4.4
      weight: 0.15
    base: 13.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.51
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ethan-allen-interiors/ethan-allen-interiors-2026-06-20T180834.png
security:
- kind: domain-security
  name: Ethan Allen Interiors Domain Security
  slug: ethan-allen-interiors-domain-security
  summary_line: TLSv1.2 · DMARC
slug: ethan-allen-interiors
tags:
- Furniture
- Home Design
- Retail
- Home Decor
- Interior Design
- Custom Furniture
- Credit Card - Furniture - Home Design - Retail
website: https://www.ethanallen.com
---
