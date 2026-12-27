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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ontrac/hosts/ontrac-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ontrac-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ontrac
- group: auth
  href: https://artifacts.apis.io/ontrac/security/ontrac-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ontrac-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ontrac.com
- group: operate
  title: ''
  type: Support
  url: https://www.ontrac.com/support/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ontrac.com/knowledge-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ontrac.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ontrac.com/privacy/
- group: other
  href: https://artifacts.apis.io/ontrac/privacy/ontrac-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ontrac-privacy-policy.yml
coverage:
  checked: '2026-10-14'
  detail: API reference endpoint returns 404 and documentation pages contain only HTML without a machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://www.ontrac.com/api/
  - status: 200
    url: https://www.ontrac.com/knowledge-center/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: OnTrac provides last‑mile delivery services for e‑commerce parcels across the western United States, offering ground, express, and specialized logistics solutions. Their platform integrates with major marketplaces and shipping software, enabling businesses to ship quickly and track packages in real time. OnTrac emphasizes reliability, speed, and customer support for both residential and commercial deliveries.
image: https://www.ontrac.com/wp-content/themes/ontrac/assets/images/ogp.jpg
layout: provider
modified: '2026-10-13'
name: OnTrac
nav: Providers
network: true
overview: 'OnTrac is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Delivery, E-Commerce, Shipping, and United States.


  The OnTrac catalog on APIs.io includes 1 Spectral governance ruleset.


  OnTrac''s developer surface includes support, documentation, and 7 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: OnTrac API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: ontrac-rules
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 15
    catalog_earned: 31.5
    catalog_earned_first_party: 0.0
    catalog_gap: 83.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 2.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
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
screenshot: https://apis.io/screenshots/ontrac/ontrac-2026-11-03T140613.png
security:
- kind: domain-security
  name: OnTrac Domain Security
  slug: ontrac-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ontrac
tags:
- Logistics
- Delivery
- E-Commerce
- Shipping
- United States
website: https://www.ontrac.com
---
