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
  href: https://artifacts.apis.io/honestbank/well-known/honestbank-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/honestbank-www-security.txt
- group: auth
  title: ''
  type: Security
  url: https://honest.co.id/vulnerability-disclosure-policy
- group: agent
  href: https://artifacts.apis.io/honestbank/llms/honestbank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/honestbank-llms.txt
- group: auth
  href: https://artifacts.apis.io/honestbank/well-known/honestbank-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/honestbank-security.txt
- group: agent
  href: https://artifacts.apis.io/honestbank/well-known/honestbank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/honestbank-well-known.yml
- group: other
  href: https://artifacts.apis.io/honestbank/hosts/honestbank-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/honestbank-hosts.yml
- group: other
  href: https://artifacts.apis.io/honestbank/vendors/honestbank-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/honestbank-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.honest.co.iden/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.honest.co.id/en/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.honest.co.id/en/news
- group: company
  title: ''
  type: Blog
  url: https://www.honest.co.id/blog
- group: auth
  href: https://artifacts.apis.io/honestbank/security/honestbank-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/honestbank-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/honestbank/security/honestbank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honestbank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.honest.co.id/
coverage:
  checked: '2026-12-04'
  detail: Honestbank provides no public developer program or API documentation on its website.
  evidence:
  - status: 200
    url: https://www.honest.co.id/
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Honestbank is an Indonesian digital banking platform offering a range of financial services including savings accounts, payments, and cash‑back rewards. The company focuses on providing seamless, mobile‑first experiences for consumers and businesses, integrating QRIS, Visa, and other payment methods. While currently the public API documentation is not openly available, Honestbank’s services are built on modern APIs that enable secure transactions and real‑time account management. This profile reflects the company’s public presence and available information as of 2026.
layout: provider
modified: '2026-12-03'
name: Honestbank
nav: Providers
network: true
overview: 'Honestbank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cashback, QRIS, Visa, Banking, and Indonesia.


  Honestbank''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 20.4
      score: 18.6
      weight: 0.15
    base: 11.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/honestbank/honestbank-2026-12-08T214934.png
security:
- kind: domain-security
  name: Honestbank Domain Security
  slug: honestbank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Honestbank Vulnerability Disclosure
  slug: honestbank-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: honestbank
tags:
- Cashback
- QRIS
- Visa
- Banking
- Indonesia
website: https://www.honest.co.id/
---
