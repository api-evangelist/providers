---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/godesi/plans/godesi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/godesi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/godesi/conformance/godesi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/godesi-conformance.yml
- group: other
  href: https://artifacts.apis.io/godesi/hosts/godesi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/godesi-hosts.yml
- group: other
  href: https://artifacts.apis.io/godesi/vendors/godesi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/godesi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://godesi.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://godesi.com/signup?next=%2Fresources%2Fnew
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://godesi.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://godesi.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://godesi.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://godesi.com/travel/guides
- group: company
  title: ''
  type: Blog
  url: https://godesi.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://godesi.com/categories/events-wedding-mandap-setup
- group: auth
  href: https://artifacts.apis.io/godesi/security/godesi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/godesi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://godesi.com
coverage:
  checked: '2026-12-02'
  detail: The provider's website presents only HTML pages without any publicly available OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://godesi.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Godesi operates a community-driven platform serving the Desi diaspora, offering a comprehensive business directory, event listings, deals, classifieds, live radio and TV streams, and a vibrant social hub. Users can discover local businesses, join community discussions, access astrology forecasts, and stay updated with news and cultural events. The site aggregates a wide range of services including real‑estate listings, job postings, travel guides, and e‑commerce coupons, aiming to connect South Asian communities worldwide.
image: https://godesi.com/og-godesi.jpg
layout: provider
modified: '2026-12-02'
name: Godesi
nav: Providers
network: true
overview: 'Godesi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Community, Directory, Event, Deals, and Media.


  Godesi''s developer surface includes signup flow, pricing, documentation, engineering blog, getting-started guide, and 9 more developer resources.'
plans:
- name: Godesi Plans Pricing
  plan_count: 4
  slug: godesi-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 18.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.37
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 43.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 17.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/godesi/godesi-2026-12-08T212702.png
security:
- kind: domain-security
  name: Godesi Domain Security
  slug: godesi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: godesi
tags:
- Community
- Directory
- Event
- Deals
- Media
website: https://godesi.com
---
