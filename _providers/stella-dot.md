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
  href: https://artifacts.apis.io/stella-dot/llms/stella-dot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stella-dot-llms.txt
- group: agent
  href: https://artifacts.apis.io/stella-dot/well-known/stella-dot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stella-dot-well-known.yml
- group: other
  href: https://artifacts.apis.io/stella-dot/hosts/stella-dot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stella-dot-hosts.yml
- group: other
  href: https://artifacts.apis.io/stella-dot/vendors/stella-dot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stella-dot-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stelladot.com/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.stelladot.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stelladot.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.stelladot.com/blogs/news
- group: docs
  title: ''
  type: Documentation
  url: https://help.stelladot.com/
- group: auth
  href: https://artifacts.apis.io/stella-dot/security/stella-dot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stella-dot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stelladot.com
created: '2026-12-17'
description: Stella & Dot is a jewelry brand offering a wide range of fashion accessories, including necklaces, bracelets, earrings, and charms. The company operates an online storefront powered by Shopify, providing free US shipping over $100, free returns, and a two‑year warranty on many items. With over 11,000 reviews and a focus on curated collections, Stella & Dot emphasizes style, quality, and customer satisfaction through its VIP Style Club and charitable initiatives.
image: http://www.stelladot.com/cdn/shop/files/S_D_FamilyofBrands_Ampersand_logo_47b42e65-1f3d-4d9a-99ed-4463bf6ae036.png?v=1688567799
layout: provider
modified: '2026-12-17'
name: Stella & Dot
nav: Providers
network: true
overview: 'Stella & Dot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Jewelry, Fashion, E-Commerce, and Accessories.


  Stella & Dot''s developer surface includes support, documentation, and 9 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.25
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
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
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
  name: Stella & Dot Domain Security
  slug: stella-dot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stella-dot
tags:
- Company
- Jewelry
- Fashion
- E-Commerce
- Accessories
website: https://stelladot.com
---
