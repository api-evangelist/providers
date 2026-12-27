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
  url: https://iliadbio.com/
- group: company
  title: ''
  type: About
  url: https://iliadbio.com/company/overview.html
- group: company
  title: ''
  type: News
  url: https://iliadbio.com/company/news.html
- group: company
  title: ''
  type: Investors
  url: https://iliadbio.com/company/for-investors.html
- group: company
  title: ''
  type: Careers
  url: https://iliadbio.com/careers.html
- group: operate
  title: ''
  type: ContactUs
  url: https://iliadbio.com/contact-us.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iliadbio.com/privacy-policy.html
- group: auth
  href: https://artifacts.apis.io/iliad-biotechnologies/security/iliad-biotechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iliad-biotechnologies-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/iliad-biotechnologies/llms/iliad-biotechnologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iliad-biotechnologies-llms.txt
- group: other
  title: ''
  type: Team
  url: https://iliadbio.com/team/executive-board.html
- group: other
  title: BPZE1 intranasal pertussis vaccine
  type: Product
  url: https://iliadbio.com/our_science/bpze1_vaccine.html
- group: other
  title: ''
  type: Pipeline
  url: https://iliadbio.com/opportunity/pipeline.html
- group: other
  title: ''
  type: Publications
  url: https://iliadbio.com/our_science/publications.html
- group: other
  href: https://artifacts.apis.io/iliad-biotechnologies/privacy/iliad-biotechnologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iliad-biotechnologies-privacy-policy.yml
coverage:
  checked: '2026-08-22'
  detail: ILiAD Biotechnologies is a clinical-stage vaccine developer whose product is BPZE1, a live attenuated intranasal pertussis vaccine in human trials — not software — and iliadbio.com is an 88-page static HTML site of science, patent PDFs and press releases where /openapi.json, /graphql, /api-docs, /llms.txt and every /.well-known/ path return a real 404, and api./docs./developer.iliadbio.com do not resolve in DNS.
  evidence:
  - status: 404
    url: https://iliadbio.com/openapi.json
  - status: 404
    url: https://iliadbio.com/graphql
  - status: 404
    url: https://iliadbio.com/.well-known/agent-card.json
  - status: 404
    url: https://iliadbio.com/llms.txt
  - status: 404
    url: https://iliadbiotech.com/.well-known/security.txt
  reason: not-a-software-company
  state: none
created: '2026-08-22'
description: 'ILiAD Biotechnologies, Inc. is a privately held, clinical-stage biotechnology company headquartered in Weston, Florida, developing BPZE1 — a live attenuated intranasal vaccine candidate designed to prevent Bordetella pertussis (whooping cough) colonization and transmission — alongside its B-Tech vector platform, which the company is exploring for infectious, allergic, autoimmune and neurodegenerative disease. The BPZE1 technology originated at Institut Pasteur de Lille and is exclusively licensed to ILiAD, which announced a $115M Series B in February 2026 and received a UK MHRA Innovation Passport designation in December 2024. ILiAD publishes a static corporate and scientific website only: as of 2026-08-22 it operates no public API, developer portal, SDK, machine-readable specification, or any other programmable surface.'
image: https://iliadbio.com/images/logo1.png
layout: provider
modified: '2026-08-22'
name: ILiAD Biotechnologies
nav: Providers
network: true
overview: 'ILiAD Biotechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Vaccines, Life Sciences, and Pharmaceuticals.


  ILiAD Biotechnologies'' developer surface includes product news and 13 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 12.1
      score: 3.0
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iliad-biotechnologies/iliad-biotechnologies-2026-09-02T145833.png
security:
- kind: domain-security
  name: ILiAD Biotechnologies Domain Security
  slug: iliad-biotechnologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: iliad-biotechnologies
tags:
- Company
- Biotechnology
- Vaccines
- Life Sciences
- Pharmaceuticals
- Health
- Immunology
- Infectious Disease
- Clinical Trials
website: https://iliadbio.com/
---
