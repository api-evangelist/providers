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
  href: https://artifacts.apis.io/touchlight/security/touchlight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/touchlight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://touchlight.com/
- group: company
  title: ''
  type: About
  url: https://touchlight.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://touchlight.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://touchlight.com/feed/
- group: operate
  title: ''
  type: Contact
  url: https://touchlight.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://touchlight.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://touchlight.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://touchlight.com/about-us/careers/
- group: agent
  href: https://artifacts.apis.io/touchlight/llms/touchlight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/touchlight-llms.txt
- group: commercial
  href: https://artifacts.apis.io/touchlight/terms/touchlight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/touchlight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/touchlight/privacy/touchlight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/touchlight-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/touchlight/data-license/touchlight-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/touchlight-data-license.yml
coverage:
  checked: '2026-08-30'
  detail: 'Touchlight sells physical genetic material — GMP-grade cell-free dbDNA constructs and custom DNA manufacturing — so its only web surface is a WordPress marketing site: there is no developer portal, no /developers, /api or docs host, and the site''s own Yoast-generated llms.txt indexes only marketing pages, news posts and an "Applications" post type with no API named anywhere.'
  evidence:
  - status: 200
    url: https://touchlight.com/llms.txt
  - status: 404
    url: https://touchlight.com/developers/
  - status: 404
    url: https://touchlight.com/api/
  - status: 404
    url: https://touchlight.com/openapi.json
  - status: 404
    url: https://touchlight.com/.well-known/api-catalog
  reason: not-a-software-company
  state: none
created: '2026-08-30'
description: Touchlight is a UK-based cell-free DNA manufacturer, founded in 2007 and headquartered in Hampton, London, that produces synthetic DNA enzymatically rather than by bacterial fermentation. Its doggybone DNA (dbDNA) platform — along with mbDNA and z-dbDNA — is a cell-free, plasmid-free DNA vector used as starting material for mRNA, viral vector (AAV, lentivirus), non-viral gene therapy, gene editing and DNA vaccine programs, manufactured at what the company describes as the first GMP-licensed facility for fully cell-free enzymatic DNA. Touchlight sells physical DNA material — off-the-shelf catalogue constructs and custom RUO-to-GMP manufacturing — and operates no developer program, public API, or machine-readable API contract of any kind.
image: https://touchlight.com/wp-content/uploads/2025/07/website_meta-1.png
layout: provider
modified: '2026-08-30'
name: Touchlight
nav: Providers
network: true
overview: 'Touchlight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, DNA Manufacturing, and Synthetic Biology.


  Touchlight''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.9
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/touchlight/touchlight-2026-09-02T163947.png
security:
- kind: domain-security
  name: Touchlight Domain Security
  slug: touchlight-domain-security
  summary_line: TLSv1.3 · DMARC
slug: touchlight
tags:
- Company
- Biotechnology
- Life Sciences
- DNA Manufacturing
- Synthetic Biology
- Gene Therapy
- Vaccines
- Contract Manufacturing
website: https://touchlight.com/
---
