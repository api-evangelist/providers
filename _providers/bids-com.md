---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.bids.com/blog
- group: auth
  href: https://artifacts.apis.io/bids-com/security/bids-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bids-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bids-com/security/bids-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bids-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bids.com/
created: '2026-09-28'
description: Bids.com operates an online auction marketplace specializing in jewelry, watches, accessories, and collectibles. The platform offers both auction and fixed-price formats, allowing users to bid on items without registration and purchase instantly after winning. With a wide selection ranging from rings and earrings to art and fashion, Bids.com provides products at significant discounts, often over 80% off retail prices. The site includes comprehensive buyer guides, shipping and return policies, and a dedicated support center, reflecting a fully operational e‑commerce experience.
layout: provider
modified: '2026-10-06'
name: Bids.com
nav: Providers
network: true
overview: 'Bids.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Auctions, Jewelry, Marketplace, and Retail.


  Bids.com''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.72
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 9.5
  previous_composite: 5.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bids-com/bids-com-2026-10-11T102118.png
security:
- kind: domain-security
  name: Bids.com Domain Security
  slug: bids-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bids.com Vulnerability Disclosure
  slug: bids-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: bids-com
tags:
- E-Commerce
- Auctions
- Jewelry
- Marketplace
- Retail
website: https://www.bids.com/
---
