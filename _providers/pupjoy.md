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
  href: https://artifacts.apis.io/pupjoy/llms/pupjoy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pupjoy-llms.txt
- group: agent
  href: https://artifacts.apis.io/pupjoy/well-known/pupjoy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pupjoy-well-known.yml
- group: other
  href: https://artifacts.apis.io/pupjoy/hosts/pupjoy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pupjoy-hosts.yml
- group: other
  href: https://artifacts.apis.io/pupjoy/vendors/pupjoy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pupjoy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pupjoy.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pupjoy.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://pupjoy.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/pupjoy/security/pupjoy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pupjoy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pupjoy.com
created: '2026-12-20'
description: PupJoy is a subscription service that delivers curated dog treats, toys, and chews directly to pet owners' doors each month. Founded to simplify pet care, the company offers a range of premium, USA‑made products, including natural chews, freeze‑dried treats, and eco‑friendly toys. Customers can customize bundles, enjoy free shipping on orders over $49, and access the PupJoy+ loyalty program for extra savings. The brand emphasizes quality, convenience, and pet wellness, catering to dogs of all sizes and breeds.
image: http://pupjoy.com/cdn/shop/files/PupJoy_Social_Sharing_1200_x_628_px.png?v=1780508286
layout: provider
modified: '2026-12-20'
name: Pupjoy
nav: Providers
network: true
overview: Pupjoy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Subscription, Pet Care, E-Commerce, and Dog Products.
random_paper: 39
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.45
  coverage:
    artifact_dirs: 8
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
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pupjoy Domain Security
  slug: pupjoy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pupjoy
tags:
- Company
- Subscription
- Pet Care
- E-Commerce
- Dog Products
website: https://pupjoy.com
---
