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
  href: https://artifacts.apis.io/bending-spoons/security/bending-spoons-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bending-spoons-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://bendingspoons.com/.well-known/security.txt
- group: design
  href: https://artifacts.apis.io/bending-spoons/conformance/bending-spoons-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bending-spoons-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bending-spoons/llms/bending-spoons-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bending-spoons-llms.txt
- group: auth
  href: https://artifacts.apis.io/bending-spoons/security/bending-spoons-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bending-spoons-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bendingspoons.com/
- group: operate
  title: ''
  type: Support
  url: https://support.bendingspoons.com/
- group: auth
  title: ''
  type: Compliance
  url: https://support.bendingspoons.com/compliance
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bndspn.com/privacy-and-cookie-policy
- group: company
  title: ''
  type: Blog
  url: https://medium.com/bendingspoons
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/bendingspoons
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BendingSpoons
- group: company
  title: ''
  type: Careers
  url: https://bendingspoons.com/careers
- group: company
  title: ''
  type: Investors
  url: https://investors.bendingspoons.com/
- group: company
  title: ''
  type: Newsroom
  url: https://investors.bendingspoons.com/newsroom
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/bendingspoons
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/bendingspoons
- group: agent
  href: https://artifacts.apis.io/bending-spoons/well-known/bending-spoons-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bending-spoons-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bending-spoons/well-known/bending-spoons-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bending-spoons-security.txt
- group: build
  href: https://artifacts.apis.io/bending-spoons/packages/bending-spoons-packages.yml
  title: ''
  type: Packages
  url: packages/bending-spoons-packages.yml
created: '2026-08-02'
description: 'Bending Spoons S.p.A. is a Milan, Italy technology company founded in 2013 that acquires established digital products and operates them for the long term rather than reselling them. Its portfolio spans more than 50 acquisitions and includes AOL, Brightcove, Eventbrite, Evernote, Harvest, Issuu, komoot, Loomly, Meetup, Remini, Splice, StreamYard, Tractive, Vimeo and WeTransfer, serving over 500 million monthly active users and more than 9 million monthly paying customers. The company listed its ordinary shares on the Nasdaq Global Select Market under the ticker BSP on 1 July 2026. Bending Spoons itself publishes no public developer API, API documentation, or developer portal at the holding-company level: every API surface in the group belongs to an individual acquired product, each profiled separately in the API Evangelist network. What the corporate entity does publish is a PGP-signed RFC 9116 security.txt, a compliance hub, a support center, an investor relations site, and
  a small set of first-party open-source Swift frameworks (Katana, Tempura).'
image: https://bendingspoons.com/favicon.ico
layout: provider
modified: '2026-08-02'
name: Bending Spoons
nav: Providers
network: true
overview: 'Bending Spoons is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Holding Company, Consumer App, Mobile App, and Software.


  Bending Spoons'' developer surface includes support, engineering blog, and 18 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 11.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 13.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bending-spoons/bending-spoons-2026-08-07T162309.png
security:
- kind: domain-security
  name: Bending Spoons Domain Security
  slug: bending-spoons-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bending Spoons Vulnerability Disclosure
  slug: bending-spoons-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: bending-spoons
tags:
- Company
- Holding Company
- Consumer App
- Mobile App
- Software
- Software-as-a-Service
- Acquisition
- Publicly Traded
- Italy
- Portfolio
website: https://bendingspoons.com/
---
