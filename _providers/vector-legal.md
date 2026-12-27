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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/vector-legal/security/vector-legal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vector-legal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vectorlegal.com/
- group: company
  title: ''
  type: Blog
  url: https://www.vectorlegal.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vectorlegal.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.vectorlegal.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.vectorlegal.com/faq
- group: company
  title: ''
  type: About
  url: https://www.vectorlegal.com/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vector-legal-in/
- group: agent
  href: https://artifacts.apis.io/vector-legal/llms/vector-legal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vector-legal-llms.txt
- group: agent
  href: https://artifacts.apis.io/vector-legal/well-known/vector-legal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vector-legal-well-known.yml
- group: other
  href: https://artifacts.apis.io/vector-legal/well-known/vector-legal-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/vector-legal-robots.txt
created: '2026-07-17'
description: Vector Legal is an AI-native law firm and legal operating system for startups, combining senior startup attorneys (averaging 10+ years of Big Law experience) with proprietary software for formation, fundraising, commercial contracts, employment and equity, and M&A, priced around outcomes rather than billable hours. Legal services are provided by Vector Legal, P.C., a licensed California law firm; the platform is built by Vector Systems, PBC. A Y Combinator Winter 2026 company headquartered in San Francisco, also backed by Base10, Palm Drive Capital, and Amino Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vector-legal.png
layout: provider
modified: '2026-07-21'
name: Vector Legal
nav: Providers
network: true
overview: 'Vector Legal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Law Firms, and Artificial Intelligence.


  Vector Legal''s developer surface includes engineering blog, support, FAQ, and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 15.1
      score: 7.6
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.52
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vector-legal/vector-legal-2026-09-02T165539.png
security:
- kind: domain-security
  name: Vector Legal Domain Security
  slug: vector-legal-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vector-legal
tags:
- Company
- Legal
- Legal Tech
- Law Firms
- Artificial Intelligence
- Startups
- Contracts
- Fundraising
website: https://www.vectorlegal.com/
---
