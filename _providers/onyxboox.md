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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal providing API documentation and resources for Onyxboox devices.
  name: Onyxboox API
  slug: onyxboox-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/onyxboox/llms/onyxboox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onyxboox-llms.txt
- group: agent
  href: https://artifacts.apis.io/onyxboox/well-known/onyxboox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onyxboox-well-known.yml
- group: other
  href: https://artifacts.apis.io/onyxboox/hosts/onyxboox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onyxboox-hosts.yml
- group: other
  href: https://artifacts.apis.io/onyxboox/vendors/onyxboox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onyxboox-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shop.boox.com/pages/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.boox.com/
- group: start
  title: ''
  type: SignUp
  url: https://shop.boox.com/account/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shop.boox.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://shop.boox.com/blogs/news
- group: docs
  title: ''
  type: Documentation
  url: https://dev.boox.com/
- group: auth
  href: https://artifacts.apis.io/onyxboox/security/onyxboox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onyxboox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shop.boox.com
created: '2026-12-17'
description: Onyxboox, operating under Onyx International Inc., designs and sells e‑ink e‑readers and accessories. The company’s official online store at shop.boox.com showcases a range of BOOX devices, including the Note Air series, Picco, and accessories, and provides support, firmware updates, and a brand story. Their site includes privacy policy, terms of service, and contact information, confirming their active commercial presence as of 2026.
image: http://shop.boox.com/cdn/shop/files/20260914-111450_grande.png?v=1789456560
layout: provider
modified: '2026-12-17'
name: Onyx International Inc.
nav: Providers
network: true
overview: 'Onyx International Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E‑ink, E‑readers, Hardware, and Consumer Electronics.


  Onyx International Inc.''s developer surface includes support, signup flow, documentation, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.29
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
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Onyx International Inc. Domain Security
  slug: onyxboox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onyxboox
tags:
- Company
- E‑ink
- E‑readers
- Hardware
- Consumer Electronics
website: https://shop.boox.com
---
