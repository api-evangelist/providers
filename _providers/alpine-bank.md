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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/alpine-bank/well-known/alpine-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alpine-bank-well-known.yml
- group: other
  href: https://artifacts.apis.io/alpine-bank/hosts/alpine-bank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alpine-bank-hosts.yml
- group: other
  href: https://artifacts.apis.io/alpine-bank/vendors/alpine-bank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alpine-bank-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alpinebank.com/terms-of-use.html
- group: operate
  title: ''
  type: Support
  url: https://www.alpinebank.com/resources/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alpinebank.com/privacy-policy.html
- group: start
  title: ''
  type: Login
  url: https://online.alpinebank.com/login
- group: company
  title: ''
  type: Blog
  url: https://blog.alpinebank.com/
- group: auth
  href: https://artifacts.apis.io/alpine-bank/security/alpine-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alpine-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alpinebank.com/
- group: commercial
  href: https://artifacts.apis.io/alpine-bank/terms/alpine-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alpine-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alpine-bank/privacy/alpine-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alpine-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alpine-bank/eligibility/alpine-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alpine-bank-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alpine-bank/ai-preferences/alpine-bank-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alpine-bank-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alpine-bank/data-license/alpine-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alpine-bank-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: Alpine Bank website provides no developer portal or machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.alpinebank.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: Alpine Bank is a Colorado‑based community‑focused financial institution offering personal and business banking services, including checking, savings, loans, mortgages, and digital banking. The bank emphasizes local engagement, transparent fees, and a range of online tools for customers.
layout: provider
modified: '2026-10-26'
name: Alpine Bank
nav: Providers
network: true
overview: 'Alpine Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Financial Services, Colorado, and Community.


  Alpine Bank''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 20.4
      score: 17.7
      weight: 0.15
    base: 15.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.7
  coverage:
    artifact_dirs: 16
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.7
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/alpine-bank/alpine-bank-2026-11-03T120720.png
security:
- kind: domain-security
  name: Alpine Bank Domain Security
  slug: alpine-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: alpine-bank
tags:
- Company
- Banking
- Financial Services
- Colorado
- Community
website: https://www.alpinebank.com/
---
