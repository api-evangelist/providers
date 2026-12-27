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
    agent_skills: verified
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
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.wander.com
- group: company
  title: ''
  type: Blog
  url: https://www.wander.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.wander.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wander.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wander.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wandercom
- group: agent
  href: https://artifacts.apis.io/wander/llms/wander-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wander-llms.txt
- group: other
  href: https://artifacts.apis.io/wander/well-known/wander-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/wander-robots.txt
- group: agent
  href: https://artifacts.apis.io/wander/well-known/wander-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wander-well-known.yml
- group: auth
  href: https://artifacts.apis.io/wander/security/wander-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wander-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/wander/terms/wander-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wander-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wander/privacy/wander-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wander-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wander/eligibility/wander-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wander-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wander/ai-preferences/wander-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wander-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wander/data-license/wander-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wander-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wandercom/kindex
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wandercom/pact
created: '2026-07-17'
description: 'Wander is a vertically integrated luxury hospitality company offering smart vacation homes with hotel-grade amenities, dedicated remote-work spaces, and 24/7 concierge service across North America. Founded by John Andrew Entwistle and headquartered in Austin, Texas, Wander powers owners and operators through WanderOS, its proprietary agentic AI operating system that automates dynamic pricing, operations, and guest support. The company raised a $50M Series B in 2025 co-led by QED Investors and Fifth Wall, with Redpoint Ventures, Uncork Capital, Starwood, and Breyer Capital participating, bringing total funding past $100M. Wander ships no public developer API, but publishes a deliberately agent-ready web surface: an llms.txt, an AI sitemap of 8,500+ markdown property pages with live 90-day pricing and availability refreshed daily, and Content-Signal AI-use permissions in robots.txt.'
image: https://assets.wander.com/www/seo/1753999968-preview2.jpg
layout: provider
modified: '2026-07-21'
name: Wander
nav: Providers
network: true
overview: 'Wander is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Travel, Hospitality, and Vacation Rentals.


  Wander''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 15.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.75
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wander/wander-2026-09-02T170434.png
security:
- kind: domain-security
  name: Wander Domain Security
  slug: wander-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: wander
tags:
- Company
- Consumer
- Travel
- Hospitality
- Vacation Rentals
- Smart Homes
- Concierge
- Artificial Intelligence
website: https://www.wander.com
---
