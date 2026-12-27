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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/omnia-fishing/hosts/omnia-fishing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/omnia-fishing-hosts.yml
- group: other
  href: https://artifacts.apis.io/omnia-fishing/vendors/omnia-fishing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/omnia-fishing-vendors.yml
- group: auth
  href: https://artifacts.apis.io/omnia-fishing/security/omnia-fishing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omnia-fishing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.omniafishing.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.omniafishing.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.omniafishing.com/terms.html
coverage:
  checked: '2026-11-30'
  detail: The website indicates Omnia Fishing closed on October 31, 2026, implying no active API.
  evidence:
  - status: 200
    url: https://www.omniafishing.com
  reason: defunct
  state: none
created: '2026-11-30'
description: Omnia Fishing was an online retailer of fishing gear and accessories, operating primarily in the United States. The company offered a catalog of rods, reels, lures, and apparel, providing customers with detailed product information, reviews, and a checkout system. It ceased operations in 2026, as indicated on its website closure notice. The former platform featured a public API for product listings, order status, and account management, which is now defunct.
layout: provider
modified: '2026-11-30'
name: Omnia Fishing
nav: Providers
network: true
overview: Omnia Fishing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fishing, E-Commerce, and Retail.
random_paper: 1
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 6.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.98
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Omnia Fishing Domain Security
  slug: omnia-fishing-domain-security
  summary_line: TLSv1.3 · DMARC
slug: omnia-fishing
tags:
- Company
- Fishing
- E-Commerce
- Retail
website: https://www.omniafishing.com
---
