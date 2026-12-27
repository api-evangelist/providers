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
  href: https://artifacts.apis.io/shopzilla/security/shopzilla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopzilla-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/shopzilla/llms/shopzilla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shopzilla-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.shopzilla.com
coverage:
  checked: '2026-08-13'
  detail: Shopzilla ships only a consumer comparison-shopping website — developer.shopzilla.com, api.shopzilla.com and docs.shopzilla.com do not resolve at all, and the publisher API program a reader might expect to find here is published under the Connexity brand at api.cnnx.link (page title "Connexity Monetization API", contact info@connexity.com), so it belongs to a Connexity profile rather than to this one.
  evidence:
  - status: 200
    url: https://api.cnnx.link/
  - status: 403
    url: https://www.shopzilla.com/.well-known/security.txt
  - status: 404
    url: https://catalog.bizrate.com/openapi.json
  - status: 400
    url: https://catalog.bizrate.com/services/catalog/v1/us/product
  - status: 200
    url: https://registry.npmjs.org/-/v1/search?text=shopzilla
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Shopzilla is a comparison-shopping brand that lets consumers search across thousands of merchants to compare products, prices, and merchant ratings. Originally launched as BizRate and later Shopzilla, Inc., the business rebranded its corporate entity to Connexity in 2014 and is today operated by Connexity, a Taboola company, alongside sibling properties such as Bizrate, Beso, and PriceGrabber. Shopzilla itself publishes no API: no Shopzilla-branded developer host resolves in DNS (developer.shopzilla.com, api.shopzilla.com and docs.shopzilla.com are all NXDOMAIN), and www.shopzilla.com sits behind an AWS CloudFront WAF that bot-challenges the root and returns HTTP 403 on every other path, including all /.well-known/ locations. The publisher/affiliate API program that was historically marketed as the Shopzilla Publisher Program is today published under the CONNEXITY brand, on Connexity-owned hosts, and is deliberately not catalogued here: the docs are titled "Connexity Monetization
  API", list info@connexity.com as the contact, and are served from api.cnnx.link and publisher-api.connexity.com. The legacy Catalog API host catalog.bizrate.com does still answer, but returns bare Tomcat errors and publishes no specification. This profile was surfaced as a portfolio company of Norwest Venture Partners; the 2026-08-13 enrichment pass probed 18 paths across three hosts, swept five package registries, and found no Shopzilla developer surface of any kind.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shopzilla.png
layout: provider
modified: '2026-08-13'
name: Shopzilla
nav: Providers
network: true
overview: Shopzilla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Comparison Shopping, Retail, E-Commerce, and Affiliate Marketing.
random_paper: 22
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.44
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shopzilla/shopzilla-2026-10-11T192717.png
security:
- kind: domain-security
  name: Shopzilla Domain Security
  slug: shopzilla-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shopzilla
tags:
- Company
- Comparison Shopping
- Retail
- E-Commerce
- Affiliate Marketing
- Price Comparison
- Product Discovery
website: https://www.shopzilla.com
---
