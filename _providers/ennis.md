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
- description: The Ennis Inc API provides access to platform services and data for enterprise integration and automation.
  name: Ennis Inc API
  slug: ennis-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/ennis/hosts/ennis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ennis-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ennis.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://selfservice.ennis.com/login
- group: commercial
  href: https://artifacts.apis.io/ennis/plans/ennis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ennis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ennis/rate-limits/ennis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ennis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ennis/finops/ennis-finops.yml
  title: ''
  type: FinOps
  url: finops/ennis-finops.yml
- group: auth
  href: https://artifacts.apis.io/ennis/security/ennis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ennis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ennis.com
- group: company
  title: ''
  type: Blog
  url: https://www.ennis.com/feed/
coverage:
  checked: '2026-12-06'
  detail: The provider's homepage returns compressed binary content and no accessible API documentation, preventing contract discovery.
  evidence:
  - status: 200
    url: https://www.ennis.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-04-19'
description: Ennis Inc, founded over a century ago, is a leading American manufacturer and supplier of printed forms, financial products, presentation folders, envelopes, tags, and labels. The company operates 50+ locations across the United States, offering a broad portfolio of brands and services that support businesses with marketing materials, distributor support, and e‑commerce tools. Its API enables programmatic access to platform services, product catalogs, order processing, and integration capabilities for enterprise customers and partners.
finops:
- has_sources: true
  method: generated
  name: Ennis Finops
  primary_unit: ''
  service_category: Print & Forms Integration
  slug: ennis-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ennis.png
layout: provider
modified: '2026-04-19'
name: Ennis
nav: Providers
network: true
overview: 'Ennis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business Forms, Printing, Promotional, Manufacturing, and Marketing.


  Ennis'' developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Ennis Plans Pricing
  plan_count: 1
  slug: ennis-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Ennis Rate Limits
  slug: ennis-rate-limits
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 14.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.73
  coverage:
    artifact_dirs: 17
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
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ennis/ennis-2026-06-20T180720.png
security:
- kind: domain-security
  name: Ennis Domain Security
  slug: ennis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ennis
tags:
- Business Forms
- Printing
- Promotional
- Manufacturing
- Marketing
website: https://www.ennis.com
---
