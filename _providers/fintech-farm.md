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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/fintech-farm/security/fintech-farm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fintech-farm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fintech-farm/security/fintech-farm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fintech-farm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fintech-farm.com/
- group: auth
  title: ''
  type: Security
  url: https://www.fintech-farm.com/security
- group: operate
  title: ''
  type: Support
  url: mailto:hello@fintech-farm.com
- group: company
  title: ''
  type: Blog
  url: https://www.fintech-farm.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fintech-Farm-Ltd
- group: agent
  href: https://artifacts.apis.io/fintech-farm/well-known/fintech-farm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fintech-farm-well-known.yml
- group: auth
  href: https://artifacts.apis.io/fintech-farm/well-known/fintech-farm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fintech-farm-security.txt
- group: agent
  href: https://artifacts.apis.io/fintech-farm/llms/fintech-farm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fintech-farm-llms.txt
- group: commercial
  href: https://artifacts.apis.io/fintech-farm/plans/fintech-farm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fintech-farm-plans-pricing.yml
coverage:
  checked: '2026-08-12'
  detail: 'Fintech Farm sells bank partnerships, not API access — it builds and operates a neobank jointly with a licensed local bank — so there is no developer portal, no API reference and no API host at all: api.fintech-farm.com, developers.fintech-farm.com and docs.fintech-farm.com are all NXDOMAIN, and the only non-public surface, dev.fintech-farm.com, answers HTTP 401 behind HTTP Basic auth.'
  evidence:
  - status: 404
    url: https://www.fintech-farm.com/developers
  - status: 404
    url: https://www.fintech-farm.com/openapi.json
  - status: 401
    url: https://dev.fintech-farm.com/
  - status: 200
    url: https://www.fintech-farm.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: Fintech Farm is a London-based fintech company that builds and operates credit-led digital banks (neobanks) in emerging markets in partnership with licensed local banks. Founded in 2020 by Dmytro Dubilet (co-founder of Monobank), Nick Bezkrovnyy and Oleksandr Vityaz, the company supplies an end-to-end stack — mobile banking apps, an AI-driven credit engine and credit-risk models, customer acquisition and retention programs, and customer service operations — and is compensated on the performance of the resulting bank. Its launches include Leobank in Azerbaijan, Liobank in Vietnam, Simbank with DosCredoBank in Kyrgyzstan, Roarbank with Unity Bank in India, Tez with Hamkorbank in Uzbekistan, and Credit+ in Morocco. Fintech Farm is a business-to-business bank-partnership provider and publishes no public developer program, API documentation or machine-readable API contract; its integration surface is delivered privately to partner banks.
image: https://fintech-farm.com/opengraph-image.jpg
layout: provider
modified: '2026-08-12'
name: Fintech Farm
nav: Providers
network: true
overview: 'Fintech Farm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Financial Services, Neobank, and Digital Banking.


  Fintech Farm''s developer surface includes support, engineering blog, and 9 more developer resources.'
plans:
- name: Fintech Farm Plans Pricing
  plan_count: 0
  slug: fintech-farm-plans-pricing
random_paper: 4
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 20.4
      score: 9.9
      weight: 0.15
    base: 8.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.22
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fintech-farm/fintech-farm-2026-09-02T145517.png
security:
- kind: domain-security
  name: Fintech Farm Domain Security
  slug: fintech-farm-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Fintech Farm Vulnerability Disclosure
  slug: fintech-farm-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: fintech-farm
tags:
- Company
- Banking
- Financial Services
- Neobank
- Digital Banking
- Fintech
- Credit
- Emerging Markets
- Banking as a Service
- Mobile Banking
website: https://www.fintech-farm.com/
---
