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
  type: Blog
  url: https://www.toryburch.com/en-us/blog/torys-blog.html
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.toryburch.com/feed/
- group: auth
  href: https://artifacts.apis.io/tory-burch/security/tory-burch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tory-burch-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tory-burch/well-known/tory-burch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tory-burch-well-known.yml
- group: build
  href: https://artifacts.apis.io/tory-burch/packages/tory-burch-packages.yml
  title: ''
  type: Packages
  url: packages/tory-burch-packages.yml
- group: design
  href: https://artifacts.apis.io/tory-burch/conformance/tory-burch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tory-burch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tory-burch/llms/tory-burch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tory-burch-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.toryburch.com/en-us/
- group: company
  title: ''
  type: About
  url: https://www.toryburch.com/en-us/about-us/
- group: operate
  title: ''
  type: Support
  url: https://www.toryburch.com/en-us/client-services/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.toryburch.com/en-us/client-services/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.toryburch.com/en-us/customer-services/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.toryburch.com/en-us/terms-of-use/content-terms-and-conditions/
- group: other
  title: ''
  type: Locations
  url: https://www.toryburch.com/en-us/stores/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tory-burch
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/toryburch
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/toryburch
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/toryburch
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/toryburch
- group: other
  title: ''
  type: Pinterest
  url: https://pinterest.com/ToryBurch
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Tory_Burch_LLC
- group: other
  title: ''
  type: Foundation
  url: https://www.toryburchfoundation.org/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/tory-burch_stock/
coverage:
  checked: '2026-08-05'
  detail: Tory Burch is a luxury fashion retailer whose product is physical goods; the only machine-readable document it serves is a retail-content llms.txt indexing 778 storefront pages, and the Apigee gateway behind www.toryburch.com/api/ answers every probed path with an ApplicationNotFound fault because no public proxy is registered on it.
  evidence:
  - status: 200
    url: https://www.toryburch.com/llms.txt
  - status: 404
    url: https://www.toryburch.com/api/graphql
  - status: 301
    url: https://www.toryburch.com/openapi.json
  - status: 404
    url: https://www.toryburch.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/toryburch
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: 'Tory Burch LLC is an American luxury women''s fashion label founded in February 2004 by designer Tory Burch and headquartered in New York City, trading under the legal entity River Light V, L.P. The privately held company designs and sells ready-to-wear clothing, designer shoes, handbags, small leather goods, jewellery, watches, eyewear, fragrance and beauty, swimwear and home decor, together with the Tory Sport activewear line, through roughly 400 boutiques worldwide, wholesale partners and a direct-to-consumer storefront at toryburch.com serving the United States, United Kingdom, the European Union and Asia. Its affiliated Tory Burch Foundation funds and educates women entrepreneurs. Tory Burch is a fashion and retail business rather than a software vendor: it operates no developer program, publishes no API documentation, SDKs or machine-readable API contract, and holds no public GitHub organisation. Its storefront is a Next.js front end on Akamai over a Salesforce Commerce
  Cloud (Demandware) commerce platform with Adobe Scene7 media, and an Apigee API gateway fronts www.toryburch.com/api/ for first-party storefront traffic only, exposing no publicly registered proxy. The one machine-readable artifact the company does publish is a site-wide llms.txt.'
image: https://s7.toryburch.com/is/image/ToryBurch/medallion-navy@2x.1200x1200.jpg
layout: provider
modified: '2026-10-06'
name: Tory Burch
nav: Providers
network: true
overview: 'Tory Burch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Luxury Goods, Apparel, and Footwear.


  Tory Burch''s developer surface includes engineering blog, support, YouTube channel, and 20 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 12.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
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
  previous_composite: 12.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tory-burch/tory-burch-2026-09-02T163935.png
security:
- kind: domain-security
  name: Tory Burch Domain Security
  slug: tory-burch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tory-burch
tags:
- Company
- Fashion
- Luxury Goods
- Apparel
- Footwear
- Handbags and Accessories
- Retail
- E-Commerce
- Direct to Consumer
- Consumer Brand
- United States
website: https://www.toryburch.com/en-us/
---
