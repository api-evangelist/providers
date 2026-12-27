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
api_count: 1
apis:
- description: ModiFace, a L'Oréal company, provides an augmented reality virtual try-on platform for beauty brands and retailers. The platform offers a software development kit (SDK), embeddable miniprogram, and AP
  name: ModiFace AR Virtual Try-On SDK and API
  slug: modiface-ar-virtual-try-on
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/loreal/security/loreal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/loreal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/loreal/security/loreal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loreal-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/loreal
- group: company
  title: ''
  type: Website
  url: https://www.loreal.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.loreal.com/en/group/
- group: other
  title: ''
  type: Brands
  url: https://www.loreal.com/en/group/brands/
- group: other
  title: ''
  type: BeautyTech
  url: https://www.loreal.com/en/group/about-loreal/our-transformation/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.loreal-finance.com/
- group: company
  title: ''
  type: News
  url: https://www.loreal.com/en/news/
- group: other
  title: ''
  type: Sustainability
  url: https://www.loreal.com/en/commitments-and-responsibilities/
- group: company
  title: ''
  type: Careers
  url: https://careers.loreal.com/
- group: other
  title: ''
  type: OpenInnovation
  url: https://www.loreal.com/en/articles/science-and-technology/open-innovation/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.loreal.com/
- group: company
  title: ''
  type: Blog
  url: https://www.loreal.com/en/news/
created: '2026-05-05'
description: L'Oréal is the world's largest cosmetics and beauty company, producing skincare, makeup, haircare, and fragrance products. The group operates a portfolio of over 35 brands, including Lancôme, Maybelline, Garnier, NYX Professional Makeup, Kérastase, La Roche-Posay, and Kiehl's, sold in over 150 countries. L'Oréal's primary developer surface is the ModiFace platform (a wholly owned subsidiary), which exposes an AR virtual try-on SDK and API for partner brands and retailers. L'Oréal Group itself does not operate a general-purpose corporate developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/loreal.png
layout: provider
modified: '2026-05-16'
name: L'Oréal
nav: Providers
network: true
overview: 'L''Oréal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Augmented Reality, Beauty, Beauty Tech, Consumer Products, and Cosmetics.


  L''Oréal''s developer surface includes product news, engineering blog, and 12 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 12.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.44
  coverage:
    artifact_dirs: 4
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loreal/loreal-2026-10-11T191155.png
security:
- kind: domain-security
  name: L'Oréal Domain Security
  slug: loreal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: L'Oréal Vulnerability Disclosure
  slug: loreal-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: loreal
tags:
- Augmented Reality
- Beauty
- Beauty Tech
- Consumer Products
- Cosmetics
- Personal Care
website: https://www.loreal.com/
---
