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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/hellometer/llms/hellometer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hellometer-llms.txt
- group: agent
  href: https://artifacts.apis.io/hellometer/well-known/hellometer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hellometer-well-known.yml
- group: other
  href: https://artifacts.apis.io/hellometer/hosts/hellometer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hellometer-hosts.yml
- group: build
  href: https://artifacts.apis.io/hellometer/integrations/hellometer-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hellometer-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hellometer/vendors/hellometer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hellometer-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hellometer/security/hellometer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hellometer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hellometer.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.hellometer.ai/resources
- group: company
  title: ''
  type: Blog
  url: https://www.hellometer.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.hellometer.ai/press
- group: company
  title: ''
  type: About
  url: https://www.hellometer.ai/about
- group: build
  title: ''
  type: Integrations
  url: https://www.hellometer.ai/integrations
- group: operate
  title: ''
  type: Support
  url: https://support.hellometer.io/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://app.hellometer.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hellometer.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hellometer.ai/privacy
created: '2026-12-16'
description: 'Hellometer is a Y Combinator-backed AI restaurant operations platform for quick-service and fast-casual restaurants, based in Santa Monica, California. It turns existing IP cameras into a live read on operations: a camera-based drive-thru timer and lobby timer that time every car and guest, kitchen monitoring, loss prevention that links POS transactions to matching footage, real-time alerts, plain-English video search and custom metrics, with an integration with the Loop dispute-management platform. Customers use a web dashboard; no public developer API is documented on its site.'
image: https://www.hellometer.ai/opengraph-image?d7ffb00150545061
layout: provider
modified: '2026-12-16'
name: Hellometer
nav: Providers
network: true
overview: 'Hellometer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Quick Service Restaurant, Computer Vision, and Artificial Intelligence.


  Hellometer''s developer surface includes documentation, engineering blog, support, and 13 more developer resources.'
plans:
- name: Hellometer Plans Pricing
  plan_count: 0
  slug: hellometer-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Hellometer Rate Limits
  slug: hellometer-rate-limits
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 14.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.45
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.9
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hellometer Domain Security
  slug: hellometer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hellometer
tags:
- Company
- Restaurant
- Quick Service Restaurant
- Computer Vision
- Artificial Intelligence
- Video Analytics
- Drive-Thru
- Loss Prevention
website: https://www.hellometer.ai/
---
