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
- description: Partner-only API access for shipping, payment, and integration partners. Not self-serve; access granted under partnership agreements.
  name: Mercari Partner API
  slug: partner-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/mercari/hosts/mercari-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mercari-hosts.yml
- group: build
  href: https://artifacts.apis.io/mercari/integrations/mercari-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mercari-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mercari/vendors/mercari-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mercari-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mercari/security/mercari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mercari-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mercari
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mercari-inc-
- group: company
  title: ''
  type: Website
  url: https://www.mercari.com/
- group: commercial
  href: https://artifacts.apis.io/mercari/plans/mercari-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mercari-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mercari/rate-limits/mercari-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mercari-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mercari/finops/mercari-finops.yml
  title: ''
  type: FinOps
  url: finops/mercari-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://about.mercari.com/en/press/news/
coverage:
  checked: '2026-12-10'
  detail: No public developer API is offered; attempts to fetch OpenAPI at https://api.mercari.com/openapi.json failed with DNS error.
  evidence:
  - status: DNS error
    url: https://api.mercari.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-05-08'
description: Mercari is a leading peer-to-peer marketplace that enables individuals to buy and sell new and used items across a wide range of categories, primarily in Japan and the United States. The platform emphasizes safety, sustainability, and community-driven commerce, offering features such as secure payments, buyer and seller protection, and AI‑enhanced fraud detection. While Mercari does not provide a public developer API, it collaborates with approved partners through private integrations for shipping, payment processing, and other services.
finops:
- has_sources: true
  method: generated
  name: Mercari Finops
  primary_unit: ''
  service_category: Marketplace
  slug: mercari-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mercari.png
layout: provider
modified: '2026-09-16'
name: Mercari
nav: Providers
network: true
overview: 'Mercari is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Resale, P2P, E-Commerce, and Peer-to-Peer.


  Mercari''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Mercari Plans Pricing
  plan_count: 1
  slug: mercari-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Mercari Rate Limits
  slug: mercari-rate-limits
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.33
  coverage:
    artifact_dirs: 14
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 6.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mercari/mercari-2026-06-20T185213.png
security:
- kind: domain-security
  name: Mercari Domain Security
  slug: mercari-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mercari
tags:
- Marketplace
- Resale
- P2P
- E-Commerce
- Peer-to-Peer
website: https://www.mercari.com/
---
