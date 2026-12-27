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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: http://www.internetbrands.com/
- group: company
  title: ''
  type: News
  url: https://www.internetbrands.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.internetbrands.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.internetbrands.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.internetbrands.com/ibterms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.internetbrands.com/privacy
- group: auth
  href: https://artifacts.apis.io/internet-brands/security/internet-brands-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/internet-brands-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/internet-brands/llms/internet-brands-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/internet-brands-llms.txt
- group: commercial
  href: https://artifacts.apis.io/internet-brands/terms/internet-brands-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/internet-brands-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/internet-brands/privacy/internet-brands-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/internet-brands-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/internet-brands/eligibility/internet-brands-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/internet-brands-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/internet-brands/ai-preferences/internet-brands-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/internet-brands-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/internet-brands/data-license/internet-brands-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/internet-brands-data-license.yml
created: '2026-07-17'
description: Internet Brands is a KKR-owned digital media and software company, founded in 1998 and headquartered in El Segundo, California, that operates a portfolio of vertical franchises across health, dental, legal, and auto/home/travel markets. Its brands include WebMD and Medscape (health), WebMD Ignite and PulsePoint (health engagement), Henry Schein One and Dentrix (dental SaaS), FindLaw and Avvo (legal), and CarsDirect and Fodor's (auto, home, and travel). It was surfaced as a portfolio company of Battery Ventures and Redpoint Ventures and added to the API Evangelist network. The holding company does not publish a single unified public developer API; developer surfaces live with its individual operating brands.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/internet-brands.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.internetbrands.com over HTTP; 10 tools listed.
  name: Internet Brands MCP Server
  slug: internet-brands
modified: '2026-07-19'
name: Internet Brands
nav: Providers
network: true
overview: 'Internet Brands is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Media, Health, Legal, and Dental.


  Internet Brands'' developer surface includes product news, engineering blog, support, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.27
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 7.0
    discoverability: 60.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/internet-brands/internet-brands-2026-07-25T222708.png
security:
- kind: domain-security
  name: Internet Brands Domain Security
  slug: internet-brands-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: internet-brands
tags:
- Company
- Digital Media
- Health
- Legal
- Dental
- Automotive
- Software-as-a-Service
- Holding Company
website: http://www.internetbrands.com/
---
