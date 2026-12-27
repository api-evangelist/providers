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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/puffin-drinkwear/llms/puffin-drinkwear-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/puffin-drinkwear-llms.txt
- group: agent
  href: https://artifacts.apis.io/puffin-drinkwear/well-known/puffin-drinkwear-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/puffin-drinkwear-well-known.yml
- group: other
  href: https://artifacts.apis.io/puffin-drinkwear/hosts/puffin-drinkwear-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/puffin-drinkwear-hosts.yml
- group: other
  href: https://artifacts.apis.io/puffin-drinkwear/vendors/puffin-drinkwear-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/puffin-drinkwear-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://puffindrinkwear.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://puffindrinkwear.com/policies/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/puffindrinkwear
- group: auth
  href: https://artifacts.apis.io/puffin-drinkwear/security/puffin-drinkwear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/puffin-drinkwear-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://puffindrinkwear.com/
- group: company
  title: ''
  type: About
  url: https://puffindrinkwear.com/pages/about-us
coverage:
  checked: '2026-12-20'
  detail: Puffin Drinkwear is an e‑commerce retailer of insulated can wear with no public developer API.
  evidence:
  - status: 200
    url: https://puffindrinkwear.com
  reason: not-a-software-company
  state: none
created: '2026-12-20'
description: Puffin Drinkwear designs and sells premium insulated can cooler sleeves and accessories for outdoor enthusiasts. Their products, like the Puffin Can Cooler, keep beverages chilled for hours during camping, tailgating, and adventures. The brand emphasizes durable, eco‑friendly designs and collaborates with partners such as Liquid Death and Realtree. Customers can shop a range of styles from sporty to lifestyle, with options for both cans and bottles.
image: http://puffindrinkwear.com/cdn/shop/files/Screenshot_2024-04-02_at_9.32.33_AM_c2044197-d774-4278-8160-83ccb34ef6c9.png?v=1712154047
layout: provider
modified: '2026-12-20'
name: Puffin Drinkwear
nav: Providers
network: true
overview: Puffin Drinkwear is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Outdoor Gear, Apparel, and Drinkware.
random_paper: 20
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Puffin Drinkwear Domain Security
  slug: puffin-drinkwear-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: puffin-drinkwear
tags:
- Company
- E-Commerce
- Outdoor Gear
- Apparel
- Drinkware
website: https://puffindrinkwear.com/
---
