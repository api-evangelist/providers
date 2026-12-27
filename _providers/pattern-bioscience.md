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
- group: auth
  href: https://artifacts.apis.io/pattern-bioscience/security/pattern-bioscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pattern-bioscience-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pattern-bioscience/llms/pattern-bioscience-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pattern-bioscience-llms.txt
- group: company
  title: ''
  type: Website
  url: https://pattern.bio/
- group: company
  title: ''
  type: About
  url: https://pattern.bio/about-us/
- group: other
  title: ''
  type: Technology
  url: https://pattern.bio/our-tech/
- group: other
  title: ''
  type: Science
  url: https://pattern.bio/our-science/
- group: company
  title: ''
  type: Blog
  url: https://pattern.bio/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://pattern.bio/feed/
- group: company
  title: ''
  type: News
  url: https://pattern.bio/news/
- group: operate
  title: ''
  type: Support
  url: https://pattern.bio/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://pattern.bio/join-us/
- group: other
  title: ''
  type: Glossary
  url: https://pattern.bio/glossary/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pattern.bio/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pattern.bio/privacy-policy/
- group: company
  title: ''
  type: Newsletter
  url: https://pattern.bio/sign-up/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/patternbio
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/pattern-bioscience
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/pattern-bioscience_stock/
- group: commercial
  href: https://artifacts.apis.io/pattern-bioscience/terms/pattern-bioscience-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pattern-bioscience-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pattern-bioscience/privacy/pattern-bioscience-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pattern-bioscience-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pattern-bioscience/eligibility/pattern-bioscience-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pattern-bioscience-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pattern-bioscience/data-license/pattern-bioscience-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pattern-bioscience-data-license.yml
coverage:
  checked: '2026-08-04'
  detail: Pattern Bioscience is a pre-commercial in vitro diagnostics manufacturer whose product is a physical Single-Cell Microbiology instrument and test panel awaiting FDA clearance; pattern.bio is a twelve-page WordPress marketing site where /api, /docs, /developers, /openapi.json and every /.well-known/ path return 404 and no api., app., docs. or developer. subdomain resolves in DNS.
  evidence:
  - status: 404
    url: https://pattern.bio/developers
  - status: 404
    url: https://pattern.bio/openapi.json
  - status: 404
    url: https://pattern.bio/.well-known/agent-card.json
  - status: 404
    url: https://pattern.bio/.well-known/security.txt
  - status: 404
    url: https://pattern.bio/llms.txt
  - status: 200
    url: https://pattern.bio/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-04'
description: 'Pattern Bioscience is a privately held in vitro diagnostics company founded in 2016 and headquartered in Austin, Texas, developing a culture-free Single-Cell Microbiology system for rapid bacterial identification and antibiotic susceptibility testing (ID/AST). The platform isolates individual bacterial cells in picoliter-scale droplets and reads the metabolic patterns those cells produce over time, using machine learning to identify the pathogen and determine phenotypic susceptibility in hours instead of the days a culture workflow requires. The company holds FDA Breakthrough Device Designation for its Pneumonia Action Panel, raised $43M in Series D financing in November 2025 to pursue FDA clearance, and is backed by Illumina Ventures, Omnimed Capital, CARB-X, the AMR Action Fund and a $22.5M BARDA contract. Pattern is pre-commercial: it publishes a marketing and news site at pattern.bio and no public API, developer portal, SDK or machine-readable specification.'
image: https://pattern.bio/wp-content/uploads/2019/10/PatternLogo_black.svg
layout: provider
modified: '2026-08-04'
name: Pattern Bioscience
nav: Providers
network: true
overview: 'Pattern Bioscience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diagnostics, Healthcare, Medical Devices, and In Vitro Diagnostics.


  Pattern Bioscience''s developer surface includes engineering blog, product news, support, and 19 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 12.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pattern-bioscience/pattern-bioscience-2026-08-07T191603.png
security:
- kind: domain-security
  name: Pattern Bioscience Domain Security
  slug: pattern-bioscience-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pattern-bioscience
tags:
- Company
- Diagnostics
- Healthcare
- Medical Devices
- In Vitro Diagnostics
- Microbiology
- Antimicrobial Resistance
- Life Sciences
- Machine Learning
- Austin
website: https://pattern.bio/
---
