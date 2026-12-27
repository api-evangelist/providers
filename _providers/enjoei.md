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
  url: https://www.enjoei.com.br/
- group: operate
  title: ''
  type: Support
  url: https://www.enjoei.com.br/ajuda
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.enjoei.com.br/ajuda/sobre-o-enjoei/politica-de-privacidade-e-termos-de-uso-do-enjoei/termos-de-uso-do-enjoei
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enjoei.com.br/politica-de-privacidade
- group: commercial
  title: ''
  type: Pricing
  url: https://www.enjoei.com.br/l/tarifas
- group: auth
  href: https://artifacts.apis.io/enjoei/security/enjoei-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enjoei-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/enjoei/terms/enjoei-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enjoei-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enjoei/privacy/enjoei-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enjoei-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enjoei/eligibility/enjoei-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enjoei-eligibility.yml
created: '2026-07-17'
description: Enjoei is a Brazilian online marketplace (brechó) for buying and selling new and pre-owned fashion, shoes, accessories, electronics, furniture, home goods, and collectibles. Founded in 2009 and headquartered in Sao Paulo, it operates a peer-to-peer resale platform and mobile app ("enjuapp") that connects individual sellers and buyers, handling listings, payments, shipping, and buyer/seller protection. Enjoei is publicly traded on Brazil's B3 exchange (ticker ENJU3). It was surfaced as a portfolio company of Bessemer Venture Partners. No public developer API, MCP server, or SDKs were found during enrichment; this profile carries the consumer-facing identity and a domain-security probe.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/enjoei.png
layout: provider
modified: '2026-07-19'
name: Enjoei
nav: Providers
network: true
overview: 'Enjoei is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Marketplace, E-Commerce, and Resale.


  Enjoei''s developer surface includes support, pricing, and 7 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.34
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enjoei/enjoei-2026-10-11T185258.png
security:
- kind: domain-security
  name: Enjoei Domain Security
  slug: enjoei-domain-security
  summary_line: TLSv1.3 · DMARC
slug: enjoei
tags:
- Company
- Consumer
- Marketplace
- E-Commerce
- Resale
- Secondhand
- Fashion
- Brazil
website: https://www.enjoei.com.br/
---
