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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API referenced on support portal but no machine-readable spec found.
  name: Ride1UP API
  slug: ride1up-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ride1up/llms/ride1up-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ride1up-llms.txt
- group: agent
  href: https://artifacts.apis.io/ride1up/well-known/ride1up-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ride1up-well-known.yml
- group: other
  href: https://artifacts.apis.io/ride1up/hosts/ride1up-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ride1up-hosts.yml
- group: other
  href: https://artifacts.apis.io/ride1up/vendors/ride1up-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ride1up-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ride1up/security/ride1up-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ride1up-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ride1up.com
- group: company
  title: ''
  type: Blog
  url: https://ride1up.com/blog/
- group: start
  title: ''
  type: Login
  url: https://ride1up.com/wp-login.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ride1up.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://ride1up.com/affiliate-home/register/
- group: operate
  title: ''
  type: Support
  url: https://support.ride1up.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ride1up.com/terms-and-conditions/
- group: company
  title: ''
  type: Blog
  url: https://ride1up.com/blog/
- group: start
  title: ''
  type: Login
  url: https://ride1up.com/wp-login.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ride1up.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://ride1up.com/affiliate-home/register/
- group: operate
  title: ''
  type: Support
  url: https://support.ride1up.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ride1up.com/terms-and-conditions/
coverage:
  checked: '2026-12-17'
  detail: Support portal provides API reference pages but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://support.ride1up.com/support/home
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Ride1UP designs and sells high-performance electric bicycles and related accessories. The company offers a range of e‑bikes featuring powerful motors, long‑range batteries, and integrated smart technology. Their online platform provides product information, dealer locations, and a support portal for owners. Ride1UP aims to make electric mobility accessible and enjoyable for a broad audience, emphasizing quality, performance, and value. The brand is recognized for its innovative designs and commitment to customer service, with a growing community of riders worldwide.
image: https://ride1up.com/wp-content/uploads/2025/02/Hompage_hero_02-21-jpg.webp
layout: provider
modified: '2026-12-17'
name: Ride1UP
nav: Providers
network: true
overview: 'Ride1UP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Bikes, Mobility, E-Bikes, and Retail.


  Ride1UP''s developer surface includes engineering blog, signup flow, support, and 15 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.39
  coverage:
    artifact_dirs: 8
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
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ride1UP Domain Security
  slug: ride1up-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ride1up
tags:
- Company
- Electric Bikes
- Mobility
- E-Bikes
- Retail
- Technology
website: https://ride1up.com
---
