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
- group: company
  title: ''
  type: Website
  url: https://www.livspace.com/
- group: company
  title: ''
  type: Blog
  url: https://www.livspace.com/in/magazine
- group: operate
  title: ''
  type: Support
  url: https://www.livspace.com/in/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.livspace.com/in/interiors/privacy
- group: auth
  href: https://artifacts.apis.io/livspace/well-known/livspace-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/livspace-security.txt
- group: agent
  href: https://artifacts.apis.io/livspace/well-known/livspace-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/livspace-well-known.yml
- group: auth
  href: https://artifacts.apis.io/livspace/security/livspace-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/livspace-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.livspace.com/responsible-disclosure-program
- group: auth
  href: https://artifacts.apis.io/livspace/security/livspace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livspace-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/livspace/llms/livspace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livspace-llms.txt
- group: other
  href: https://artifacts.apis.io/livspace/privacy/livspace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/livspace-privacy-policy.yml
created: '2026-07-17'
description: 'Livspace is India''s largest home interior design and renovation company, founded in 2014 and headquartered in Bangalore. It runs an end-to-end, technology-driven interiors platform: free design consultation, in-browser 3D visualisation, factory-made modular products (kitchens, wardrobes, storage), and managed on-site installation, backed by a lifetime warranty on modular products. Livspace serves 125+ cities across India through 100+ Experience Centres and a network of interior designers, covering full-home interiors, modular kitchens, false ceilings, flooring, painting and related fit-out services. It is a Bessemer Venture Partners portfolio company. This profile currently exposes no public developer API or SDK surface; enrichment captured its public security, well-known, and llms.txt surfaces.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/livspace.png
layout: provider
modified: '2026-07-20'
name: Livspace
nav: Providers
network: true
overview: 'Livspace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Interior Design, Home Renovation, and Home Improvement.


  Livspace''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 10.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/livspace/livspace-2026-07-25T225408.png
security:
- kind: domain-security
  name: Livspace Domain Security
  slug: livspace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Livspace Vulnerability Disclosure
  slug: livspace-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: livspace
tags:
- Company
- Consumer
- Interior Design
- Home Renovation
- Home Improvement
- Modular Kitchens
- Home Services
- India
- E-Commerce
website: https://www.livspace.com/
---
