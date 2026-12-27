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
api_count: 1
apis:
- description: Provides gym access APIs (not publicly documented).
  name: HybridAF API
  slug: hybridaf-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/hybridaf/hosts/hybridaf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hybridaf-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://services.hybridaf.com/home/login
- group: auth
  href: https://artifacts.apis.io/hybridaf/security/hybridaf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hybridaf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hybridaf.com/
- group: company
  title: ''
  type: Blog
  url: https://hybridaf.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://hybridaf.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.hybridaf.com/portal/en/kb/hybrid-af
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hybridaf.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hybridaf.com/privacy-policy-and-accessibility
coverage:
  checked: '2026-11-16'
  detail: No machine‑readable API specification is published; the pricing page describes the service but provides no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL files.
  evidence:
  - status: 200
    url: https://hybridaf.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: HybridAF provides a 24/7 gym access solution that enables members to enter facilities at any time using a mobile app, eliminating the need for keys, fobs, or staff at the door. The platform integrates with existing gym management software, offers hardware installation, and includes features like camera tailgate detection and electronic waivers. It serves over 750 gyms worldwide, delivering secure, unattended entry and attendance tracking to boost revenue and member satisfaction.
image: https://www.hybridaf.com/images/home-hero.jpg
layout: provider
modified: '2026-11-16'
name: HybridAF
nav: Providers
network: true
overview: 'HybridAF is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fitness, Access Control, Software-as-a-Service, and Gym Management.


  HybridAF''s developer surface includes engineering blog, pricing, support, and 6 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 14.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hybridaf/hybridaf-2026-12-08T215541.png
security:
- kind: domain-security
  name: HybridAF Domain Security
  slug: hybridaf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hybridaf
tags:
- Company
- Fitness
- Access Control
- Software-as-a-Service
- Gym Management
website: https://hybridaf.com/
---
