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
api_count: 1
apis:
- description: API reference (currently unavailable) as described on the About page.
  name: The Bitcoin Company API
  slug: the-bitcoin-company-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/the-bitcoin-company/hosts/the-bitcoin-company-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-bitcoin-company-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-bitcoin-company/vendors/the-bitcoin-company-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the-bitcoin-company-vendors.yml
- group: auth
  href: https://artifacts.apis.io/the-bitcoin-company/security/the-bitcoin-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-bitcoin-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thebitcoincompany.com/
- group: docs
  title: ''
  type: Documentation
  url: https://thebitcoincompany.com/about.html
- group: start
  title: ''
  type: GettingStarted
  url: https://thebitcoincompany.com/download.html
- group: operate
  title: ''
  type: Support
  url: https://thebitcoincompany.com/contact.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thebitcoincompany.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thebitcoincompany.com/privacy.html
- group: start
  title: ''
  type: SignUp
  url: https://thebitcoincompany.com/index.html
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI or other machine-readable contract found despite public docs.
  evidence:
  - status: 404
    url: https://api.thebitcoincompany.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: 'The Bitcoin Company is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://uploads-ssl.webflow.com/6417b54c3c99852cc1168c13/6435ffcdf636467185a17313_Home%20OG.jpg
layout: provider
modified: '2026-12-23'
name: The Bitcoin Company
nav: Providers
network: true
overview: 'The Bitcoin Company is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gift Cards, Prepaid Cards, and Stablecoins.


  The Bitcoin Company''s developer surface includes documentation, getting-started guide, support, signup flow, and 6 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.9
      facet: regulatory
      mean: 19.5
      score: 6.8
      weight: 0.15
    base: 14.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Bitcoin Company Domain Security
  slug: the-bitcoin-company-domain-security
  summary_line: TLSv1.3 · DMARC
slug: the-bitcoin-company
tags:
- Gift Cards
- Prepaid Cards
- Stablecoins
website: https://thebitcoincompany.com/
---
