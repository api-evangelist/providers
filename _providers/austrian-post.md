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
- group: auth
  href: https://artifacts.apis.io/austrian-post/security/austrian-post-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/austrian-post-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/austrian-post/well-known/austrian-post-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/austrian-post-security.txt
- group: auth
  href: https://artifacts.apis.io/austrian-post/well-known/austrian-post-post-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/austrian-post-post-security.txt
- group: auth
  href: https://artifacts.apis.io/austrian-post/well-known/austrian-post-ella-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/austrian-post-ella-security.txt
- group: agent
  href: https://artifacts.apis.io/austrian-post/well-known/austrian-post-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/austrian-post-well-known.yml
- group: other
  href: https://artifacts.apis.io/austrian-post/hosts/austrian-post-hosts.yml
  title: ''
  type: Hosts
  url: hosts/austrian-post-hosts.yml
- group: other
  href: https://artifacts.apis.io/austrian-post/vendors/austrian-post-vendors.yml
  title: ''
  type: Vendors
  url: vendors/austrian-post-vendors.yml
- group: auth
  href: https://artifacts.apis.io/austrian-post/security/austrian-post-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/austrian-post-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/austrian-post/security/austrian-post-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/austrian-post-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://post.at/
- group: docs
  title: ''
  type: Documentation
  url: https://www.post.at/en
- group: company
  title: ''
  type: Blog
  url: https://www.post.at/en/p/blog
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.post.at/en/ir/c/investor-relations
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.post.at/en/i/c/data-protection
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.post.at/en/i/c/gtc
- group: operate
  title: ''
  type: Support
  url: https://www.post.at/en/p/c/faq
- group: other
  href: https://artifacts.apis.io/austrian-post/privacy/austrian-post-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/austrian-post-privacy-policy.yml
created: '2026-10-27'
description: Austrian Post (Post AG) is Austria’s national postal service provider, offering a wide range of mail, parcel, logistics, and digital services. The company operates an extensive network of post offices and delivery infrastructure, supporting both domestic and international shipments. Its online platform provides rate calculators, tracking, e‑letter services, and business solutions such as bulk mailing and e‑commerce fulfillment. The website also hosts corporate information, investor relations, sustainability initiatives, and a blog with updates on services and innovations.
image: https://assets.post.at/-/media/Bilder/Open-Graph/OG-Post-Start.jpg?rev=69a56f14-d066-426a-96a5-21e57281f7d8
layout: provider
modified: '2026-10-27'
name: Austrian Post (Post AG)
nav: Providers
network: true
overview: 'Austrian Post (Post AG) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Postal, Logistics, Austria, and Services.


  Austrian Post (Post AG)''s developer surface includes documentation, engineering blog, support, and 14 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 14.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/austrian-post/austrian-post-2026-11-03T121352.png
security:
- kind: domain-security
  name: Austrian Post (Post AG) Domain Security
  slug: austrian-post-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Austrian Post (Post AG) Vulnerability Disclosure
  slug: austrian-post-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: austrian-post
tags:
- Company
- Postal
- Logistics
- Austria
- Services
website: https://post.at/
---
