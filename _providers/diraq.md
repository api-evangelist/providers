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
  href: https://artifacts.apis.io/diraq/security/diraq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diraq-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/diraq/llms/diraq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/diraq-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.diraq.com/
- group: company
  title: ''
  type: Blog
  url: https://www.diraq.com/newsdesk
- group: company
  title: ''
  type: BlogRSS
  url: https://www.diraq.com/newsdesk?format=rss
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.diraq.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.diraq.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.diraq.com/contact
- group: company
  title: ''
  type: About
  url: https://www.diraq.com/about
- group: other
  title: ''
  type: Research
  url: https://www.diraq.com/research-papers
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/diraq-stock
- group: commercial
  href: https://artifacts.apis.io/diraq/terms/diraq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/diraq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/diraq/privacy/diraq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/diraq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/diraq/eligibility/diraq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/diraq-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/diraq/data-license/diraq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/diraq-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Diraq is a pre-commercial silicon-spin-qubit hardware company whose entire public web presence is a nine-page Squarespace marketing site — home, technology, about, contact, research papers, research insights, newsdesk, privacy, terms — with no developer, docs, or API page in its own sitemap; the one API-shaped hostname, api.diraq.com, is a CNAME to ghs.googlehosted.com that 302-redirects to the marketing site and 404s every spec path.
  evidence:
  - status: 200
    url: https://www.diraq.com/sitemap.xml
  - status: 404
    url: https://api.diraq.com/openapi.json
  - status: 302
    url: https://api.diraq.com/
  - status: 404
    url: https://www.diraq.com/llms.txt
  - status: 404
    url: https://www.diraq.com/.well-known/agent-card.json
  - status: 404
    url: https://www.diraq.com/docs
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: 'Diraq is a quantum computing company headquartered in Sydney, Australia, with offices in Palo Alto, California and Boston, Massachusetts. Spun out of UNSW Sydney in 2022 by Professor Andrew Dzurak, Diraq builds quantum processors from silicon spin qubits — quantum information encoded in the spin of single electrons held in quantum dots formed inside structures derived from conventional CMOS transistors, so the qubits can be fabricated on standard semiconductor foundry lines. The company works with imec, NVIDIA and Quantum Machines, has advanced through DARPA''s utility-scale quantum computing initiative, and targets a first commercial processor toward the end of the decade. Diraq is a pre-commercial hardware and research organization: as of this profile it publishes no developer program, public API, SDK, or machine-readable contract of any kind, and its stated commercial pathway — cloud access to its processors — is still on the roadmap rather than in market.'
image: https://www.diraq.com/favicon.ico
layout: provider
modified: '2026-08-12'
name: Diraq
nav: Providers
network: true
overview: 'Diraq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum Computing, Semiconductors, Deep Tech, and Hardware.


  Diraq''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
  coverage:
    artifact_dirs: 12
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
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 12.2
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
screenshot: https://apis.io/screenshots/diraq/diraq-2026-09-02T145244.png
security:
- kind: domain-security
  name: Diraq Domain Security
  slug: diraq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: diraq
tags:
- Company
- Quantum Computing
- Semiconductors
- Deep Tech
- Hardware
- Research
- Australia
website: https://www.diraq.com/
---
