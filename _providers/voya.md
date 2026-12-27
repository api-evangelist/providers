---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.voya.de/blog
- group: auth
  href: https://artifacts.apis.io/voya/security/voya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voya-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voya.ai
- group: company
  title: ''
  type: Website
  url: https://www.voya.de/
- group: agent
  href: https://artifacts.apis.io/voya/llms/voya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voya-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voya.de/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voya.de/datenschutz
- group: other
  title: ''
  type: Imprint
  url: https://www.voya.de/impressum
- group: company
  title: ''
  type: Careers
  url: https://www.voya.de/karriere
- group: operate
  title: ''
  type: Contact
  url: https://www.voya.de/kontakt
- group: commercial
  href: https://artifacts.apis.io/voya/terms/voya-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voya-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/voya/privacy/voya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voya-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/voya/eligibility/voya-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voya-eligibility.yml
created: '2026-07-17'
description: Voya GmbH is a software development and consulting company based in Hamburg, Germany, with nearshore TechHubs in Bucharest and Cluj, Romania. Founded in 2015 as an AI-powered chat-based business-travel booking platform backed by 500 Global, it became a wholly-owned Volkswagen Group subsidiary and has been an independent, founder-led company again since November 2024. Today Voya delivers end-to-end software development, applied AI solutions, and engineering team building for automotive, mobility, and travel clients including Volkswagen, Audi, CARIAD, Deutsche Bahn, and Lufthansa City Center. TISAX certified. Voya publishes no public API or developer portal.
image: https://cdn.sanity.io/images/sn6yku2f/production/5dde5c37671f13ee0494bf1e4264e5f7238abb63-1200x630.png
layout: provider
modified: '2026-10-06'
name: Voya
nav: Providers
network: true
overview: 'Voya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software Development, Consulting, Artificial Intelligence, and Automotive.


  Voya''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.63
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.6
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
screenshot: https://apis.io/screenshots/voya/voya-2026-09-02T170257.png
security:
- kind: domain-security
  name: Voya Domain Security
  slug: voya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: voya
tags:
- Company
- Software Development
- Consulting
- Artificial Intelligence
- Automotive
- Mobility
- Travel
- Nearshoring
website: https://voya.ai
---
