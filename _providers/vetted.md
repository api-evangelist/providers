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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://vetted.ai/
- group: start
  title: ''
  type: SignUp
  url: https://join.vetted.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://join.vetted.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://join.vetted.ai/privacy
- group: auth
  href: https://artifacts.apis.io/vetted/security/vetted-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vetted-domain-security.yml
- group: build
  href: https://artifacts.apis.io/vetted/packages/vetted-packages.yml
  title: ''
  type: Packages
  url: packages/vetted-packages.yml
- group: build
  href: https://artifacts.apis.io/vetted/packages/vetted-packages.yml
  title: ''
  type: SDKs
  url: packages/vetted-packages.yml
- group: other
  href: https://artifacts.apis.io/vetted/privacy/vetted-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vetted-privacy-policy.yml
created: '2026-07-17'
description: Vetted (formerly Lustre) is a San Francisco based AI-powered shopping research assistant that helps consumers find the best products and lowest prices. The service analyzes reviews and recommendations from trusted sources such as Reddit, YouTube, user reviews, and expert articles to surface the most recommended brands and products for a shopper's needs, then compares retailers to identify the best available price. Vetted is delivered as consumer iOS and Android mobile apps and a web experience, and is backed by Index Ventures. It exposes no public developer API, documentation, or developer portal at this time (api.vetted.ai serves the mobile apps as a private backend). This profile was added to the API Evangelist network as a portfolio-lead stub.
image: https://vetted.ai/opengraph-image.png
layout: provider
modified: '2026-07-21'
name: Vetted
nav: Providers
network: true
overview: 'Vetted is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Shopping, E-Commerce, and Product Discovery.


  Vetted''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.69
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vetted/vetted-2026-09-02T165830.png
security:
- kind: domain-security
  name: Vetted Domain Security
  slug: vetted-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vetted
tags:
- Company
- Artificial Intelligence
- Shopping
- E-Commerce
- Product Discovery
- Consumer
- Recommendations
website: https://vetted.ai/
---
