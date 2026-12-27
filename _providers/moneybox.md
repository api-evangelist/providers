---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.moneyboxapp.com/
- group: company
  title: ''
  type: Blog
  url: https://www.moneyboxapp.com/tech-blog/
- group: operate
  title: ''
  type: Support
  url: https://www.moneyboxapp.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moneyboxapp.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moneyboxapp.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MoneyBox
- group: auth
  href: https://artifacts.apis.io/moneybox/well-known/moneybox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moneybox-security.txt
- group: agent
  href: https://artifacts.apis.io/moneybox/well-known/moneybox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moneybox-well-known.yml
- group: auth
  href: https://artifacts.apis.io/moneybox/security/moneybox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moneybox-domain-security.yml
- group: design
  href: https://artifacts.apis.io/moneybox/conformance/moneybox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moneybox-conformance.yml
- group: agent
  href: https://artifacts.apis.io/moneybox/llms/moneybox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moneybox-llms.txt
- group: commercial
  href: https://artifacts.apis.io/moneybox/plans/moneybox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moneybox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/moneybox/rate-limits/moneybox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moneybox-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/moneybox/security/moneybox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/moneybox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/moneybox/security/moneybox-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/moneybox-vulnerability-disclosure.yml
coverage:
  checked: '2026-08-26'
  detail: Moneybox is a consumer savings and investing app that CONSUMES bank open banking APIs as a listed UK account aggregator; it ships no developer portal, no API reference and no machine-readable contract, and 7,075 archived moneyboxapp.com URLs contain not one /api, /developers or /docs path.
  evidence:
  - status: 200
    url: https://www.openbanking.org.uk/apps/moneybox-2/
  - status: 200
    url: https://apitracker.io/a/moneyboxapp
  - status: 403
    url: https://api.moneyboxapp.com/openapi.json
  - status: 200
    url: https://www.moneyboxapp.com/.well-known/security.txt
  - status: 200
    url: https://api.github.com/orgs/MoneyBox/repos
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Moneybox is a London-based digital wealth management company, operating as Digital Moneybox Limited, whose mobile app helps people in the United Kingdom save and invest — round-ups on everyday spending, Stocks & Shares ISAs, Cash ISAs, Lifetime ISAs, general investment accounts, savings accounts and personal pensions including pension consolidation. It is authorised and regulated by the Financial Conduct Authority and appears in the UK Open Banking app directory as an account aggregator, meaning it CONSUMES bank open banking APIs to read customer transactions rather than publishing an API of its own. As profiled on 2026-08-26, Moneybox runs no public developer program: no developer portal, API reference, machine-readable specification, SDK, sandbox or partner API surface exists on any Moneybox-controlled host. The one machine-readable artifact it publishes is an RFC 9116 security.txt served from every moneyboxapp.com host.'
image: https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/d2/28/64/d2286435-aee9-3e84-5794-af0a706a247a/AppIcon-0-0-1x_U007epad-0-1-0-85-220.png/512x512bb.jpg
layout: provider
modified: '2026-08-26'
name: Moneybox
nav: Providers
network: true
overview: 'Moneybox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Wealth Management, and Savings.


  Moneybox''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: Moneybox Plans Pricing
  plan_count: 0
  slug: moneybox-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Moneybox Rate Limits
  slug: moneybox-rate-limits
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.17
      facet: regulatory
      mean: 20.4
      score: 21.5
      weight: 0.15
    base: 14.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.55
  coverage:
    artifact_dirs: 11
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
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 14.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moneybox/moneybox-2026-10-11T191034.png
security:
- kind: domain-security
  name: Moneybox Domain Security
  slug: moneybox-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Moneybox Vulnerability Disclosure
  slug: moneybox-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: moneybox
tags:
- Company
- Financial Services
- Fintech
- Wealth Management
- Savings
- Investing
- Pensions
- Open Banking
- Consumer Finance
- Mobile App
- United Kingdom
website: https://www.moneyboxapp.com/
---
