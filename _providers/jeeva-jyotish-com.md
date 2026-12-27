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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/jeeva-jyotish-com/hosts/jeeva-jyotish-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jeeva-jyotish-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jeeva-jyotish-com/vendors/jeeva-jyotish-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jeeva-jyotish-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jeeva-jyotish-com/security/jeeva-jyotish-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jeeva-jyotish-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jeeva-jyotish.com/
- group: docs
  title: ''
  type: Documentation
  url: https://jeeva-jyotish.com/en/reference
- group: docs
  title: ''
  type: APIReference
  url: https://jeeva-jyotish.com/en/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://jeeva-jyotish.com/en/
- group: company
  title: ''
  type: Blog
  url: https://jeeva-jyotish.com/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jeeva-jyotish.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jeeva-jyotish.com/en/terms
- group: operate
  title: ''
  type: Support
  url: https://jeeva-jyotish.com/en/contact
coverage:
  checked: '2026-11-13'
  detail: Documentation pages are HTML/JS without a published OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contract.
  evidence:
  - status: 200
    url: https://jeeva-jyotish.com/en/reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Jyotish Life Mapper provides a Vedic astrology based life navigation tool that computes a complete birth chart and presents it as an interactive timeline. Users can explore planetary placements, dasha periods, yogas, and receive classical remedies. The service emphasizes deterministic calculations using the Swiss Ephemeris and does not employ generative AI. It offers features like Kundli matching, Guna Milan compatibility, and a reference library of astrological factors.
image: https://jeeva-jyotish.com/en/opengraph-image?2e419de5a30f1827
layout: provider
modified: '2026-11-12'
name: Jyotish Life Mapper
nav: Providers
network: true
overview: 'Jyotish Life Mapper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Astrology, Vedic, Life Mapping, and Charting.


  Jyotish Life Mapper''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, and 6 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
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
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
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
screenshot: https://apis.io/screenshots/jeeva-jyotish-com/jeeva-jyotish-com-2026-12-08T221700.png
security:
- kind: domain-security
  name: Jyotish Life Mapper Domain Security
  slug: jeeva-jyotish-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jeeva-jyotish-com
tags:
- Company
- Astrology
- Vedic
- Life Mapping
- Charting
- Open Source
website: https://jeeva-jyotish.com/
---
