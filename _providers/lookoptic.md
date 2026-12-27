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
  href: https://artifacts.apis.io/lookoptic/llms/lookoptic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lookoptic-llms.txt
- group: agent
  href: https://artifacts.apis.io/lookoptic/well-known/lookoptic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lookoptic-well-known.yml
- group: other
  href: https://artifacts.apis.io/lookoptic/hosts/lookoptic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lookoptic-hosts.yml
- group: other
  href: https://artifacts.apis.io/lookoptic/vendors/lookoptic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lookoptic-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lookoptic.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lookoptic.com/policies/privacy-policy
- group: auth
  href: https://artifacts.apis.io/lookoptic/security/lookoptic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lookoptic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lookoptic.com
coverage:
  checked: '2026-12-06'
  detail: Only a GraphQL endpoint is reachable but schema introspection requires POST, which is disallowed, so no machine‑readable contract was obtained.
  evidence:
  - status: 200
    url: https://www.lookoptic.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Lookoptic is an online retailer specializing in high-quality reading glasses, progressive lenses, blue‑light glasses, and sunglasses. Founded to address the lack of stylish, affordable readers, the company offers a wide range of classic styles and colors, with a focus on durability and customer satisfaction. Their mission is to provide consumers with premium optical accessories that are easy to purchase online, backed by fast shipping, a one‑year guarantee, and a 90‑day return policy.
image: http://www.lookoptic.com/cdn/shop/files/insert-logo_30c54b0f-70c5-46f9-854a-01622b0a8102.png?v=1787858775
layout: provider
modified: '2026-12-06'
name: Lookoptic
nav: Providers
network: true
overview: Lookoptic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Eyewear, Reading Glasses, and Online Store.
random_paper: 20
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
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
screenshot: https://apis.io/screenshots/lookoptic/lookoptic-2026-12-08T225303.png
security:
- kind: domain-security
  name: Lookoptic Domain Security
  slug: lookoptic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lookoptic
tags:
- Company
- Retail
- Eyewear
- Reading Glasses
- Online Store
website: https://www.lookoptic.com
---
