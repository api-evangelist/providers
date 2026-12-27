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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API providing access to store policies, FAQs and other shop information.
  name: Khloud GraphQL API
  slug: khloud-graphql-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/khloud/llms/khloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/khloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/khloud/well-known/khloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/khloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/khloud/hosts/khloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/khloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/khloud/vendors/khloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/khloud-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://khloudfoods.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://khloudfoods.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://khloudfoods.com/blogs/news
- group: company
  title: ''
  type: Website
  url: https://khloudfoods.com
- group: auth
  href: https://artifacts.apis.io/khloud/security/khloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/khloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/khloud/security/khloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/khloud-domain-security.yml
created: '2026-12-05'
description: Khloud is a consumer snack brand offering protein‑rich popcorn and chips, founded by Khloé Kardashian. The company operates an e‑commerce storefront at khloudfoods.com, featuring a variety of flavored protein popcorn, collagen‑infused chips, and subscription options. It emphasizes high‑protein, low‑sugar snacks for health‑conscious customers and provides detailed product pages, FAQs, shipping policies, and store locator information.
image: http://khloudfoods.com/cdn/shop/files/KhloudOGImage.jpg?v=1745891316&width=900
layout: provider
modified: '2026-12-05'
name: Khloud
nav: Providers
network: true
overview: Khloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Consumer, Snacks, Proteins, E-Commerce, and Khloé Kardashian.
random_paper: 7
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/khloud/khloud-2026-12-08T222723.png
security:
- kind: domain-security
  name: Khloud Domain Security
  slug: khloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Khloud Vulnerability Disclosure
  slug: khloud-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: khloud
tags:
- Consumer
- Snacks
- Proteins
- E-Commerce
- Khloé Kardashian
website: https://khloudfoods.com
---
