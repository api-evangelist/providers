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
- group: auth
  href: https://artifacts.apis.io/desjardins/security/desjardins-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/desjardins-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/desjardins/security/desjardins-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/desjardins-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.desjardins.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/desjardins
- group: company
  title: ''
  type: Blog
  url: https://blogues.desjardins.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.desjardins.com/ca/privacy/index.jsp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.desjardins.com/en/terms-use-legal-notes.html
- group: auth
  title: ''
  type: Security
  url: https://www.desjardins.com/en/security.html
- group: operate
  title: ''
  type: Support
  url: https://www.desjardins.com/en/contact-us.html
- group: agent
  href: https://artifacts.apis.io/desjardins/well-known/desjardins-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/desjardins-well-known.yml
- group: auth
  href: https://artifacts.apis.io/desjardins/well-known/desjardins-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/desjardins-security.txt
- group: agent
  href: https://artifacts.apis.io/desjardins/llms/desjardins-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/desjardins-llms.txt
- group: commercial
  href: https://artifacts.apis.io/desjardins/terms/desjardins-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/desjardins-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/desjardins/privacy/desjardins-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/desjardins-privacy-policy.yml
created: '2026-07-23'
description: Desjardins Group (Mouvement Desjardins) is the largest cooperative financial group in North America, founded in 1900 in Lévis, Quebec by Alphonse Desjardins. It is a federation of caisses populaires (member-owned credit unions) rather than a share-capital chartered bank, comprising the Fédération des caisses Desjardins du Québec and its subsidiaries, the caisses in Quebec and the Caisse Desjardins Ontario Credit Union, regulated in Quebec by the Autorité des marchés financiers (AMF). It holds roughly CAD $470 billion in assets and serves more than 7.8 million members and clients with personal, business, wealth-management and insurance products. On open finance, Desjardins publishes no first-party public developer portal or downloadable API specification; developer.desjardins.com and other API-portal subdomains do not resolve, and consumer financial-data access is delivered today through third-party aggregators (Flinks, Plaid, Finicity, Tink) via screen-scraping/aggregator connectivity
  rather than a documented Desjardins API. Canada's Consumer-Driven Banking (open-banking) framework is legislated (Budget 2024/2025, overseen by the FCAC) but not yet operational; as a cooperative outside the Big Six, Desjardins may opt in to Phase 1 rather than being mandated.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Desjardins Group
nav: Providers
network: true
overview: 'Desjardins Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Credit Union, and Caisse Populaire.


  Desjardins Group''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 20.4
      score: 17.7
      weight: 0.15
    base: 13.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/desjardins/desjardins-2026-07-25T211754.png
security:
- kind: domain-security
  name: Desjardins Group Domain Security
  slug: desjardins-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Desjardins Group Vulnerability Disclosure
  slug: desjardins-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: desjardins
tags:
- Financial Services
- Banking
- Canada
- Credit Union
- Caisse Populaire
- Cooperative
- Consumer-Driven Banking
- Quebec
website: https://www.desjardins.com/
---
