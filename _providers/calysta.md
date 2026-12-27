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
  href: https://artifacts.apis.io/calysta/security/calysta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calysta-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/calysta/llms/calysta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calysta-llms.txt
- group: company
  title: ''
  type: Website
  url: https://calysta.com/
- group: company
  title: ''
  type: About
  url: https://calysta.com/who-we-are/
- group: company
  title: ''
  type: Blog
  url: https://calysta.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://calysta.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://calysta.com/contacts/
- group: company
  title: ''
  type: Careers
  url: https://calysta.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calysta.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calysta.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/calysta-energy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/feedkind
- group: commercial
  href: https://artifacts.apis.io/calysta/terms/calysta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calysta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calysta/privacy/calysta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calysta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calysta/eligibility/calysta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calysta-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/calysta/data-license/calysta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calysta-data-license.yml
coverage:
  checked: '2026-08-09'
  detail: Calysta sells single-cell protein ingredients (FeedKind, Positive Protein) manufactured by an industrial gas-fermentation process; its complete 33-page WordPress sitemap has no developer, docs or API page, and the only machine-readable surface on the host is the stock WordPress REST API at /wp-json/ whose 273 routes are all core or third-party plugin namespaces with no first-party Calysta namespace.
  evidence:
  - status: 200
    url: https://calysta.com/wp-sitemap.xml
  - status: 404
    url: https://calysta.com/llms.txt
  - status: 404
    url: https://calysta.com/.well-known/security.txt
  - status: 200
    url: https://calysta.com/zzz-api-evangelist-control.json
  - status: 200
    url: https://calysta.com/.well-known/agent-card.json
  - status: 0
    url: https://api.calysta.com/
  reason: not-a-software-company
  state: none
created: '2026-08-09'
description: Calysta, Inc. is a cellular agriculture company founded in 2012 and headquartered in San Mateo, California, with operations in Memphis, Tennessee (NouriTech), Wilton/Teesside in the United Kingdom (Calysta UK Ltd.) and Singapore (Calysta Asia Pte Ltd.). It produces protein ingredients through a patented gas-fermentation platform in which a naturally-occurring microorganism converts carbon and energy into a non-GMO single-cell protein, using no arable land and no plant or animal inputs. Its product family includes FeedKind for aquaculture and livestock, FeedKind Pet, FeedKind Net Zero and Positive Protein for human food ingredients; FeedKind Aqua is sold globally through Calysseo, a 50/50 joint venture with Adisseo whose first production plant in China manufactures thousands of tonnes per year. Calysta sells physical protein ingredients to feed and food manufacturers — its fermentation platform is industrial process technology, not commercial software — and it publishes no public
  API, developer portal, SDK, or machine-readable specification.
image: https://calysta.com/wp-content/uploads/2022/03/calystalogo-1.png
layout: provider
modified: '2026-08-09'
name: Calysta
nav: Providers
network: true
overview: 'Calysta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Cellular Agriculture, Fermentation, and Alternative Protein.


  Calysta''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.91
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calysta/calysta-2026-09-02T145008.png
security:
- kind: domain-security
  name: Calysta Domain Security
  slug: calysta-domain-security
  summary_line: TLSv1.3 · DMARC
slug: calysta
tags:
- Company
- Biotechnology
- Cellular Agriculture
- Fermentation
- Alternative Protein
- Animal Feed
- Aquaculture
- Food Ingredients
- Sustainability
- Pet Nutrition
website: https://calysta.com/
---
