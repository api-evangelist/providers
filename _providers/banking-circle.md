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
- group: other
  href: https://artifacts.apis.io/banking-circle/hosts/banking-circle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/banking-circle-hosts.yml
- group: other
  href: https://artifacts.apis.io/banking-circle/vendors/banking-circle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/banking-circle-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bankingcircle.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://support.bankingcircle.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://bankingcircleconnect.statuspage.io/
- group: start
  title: ''
  type: SignUp
  url: https://www.bankingcircle.com/sign-up-to-the-banking-circle-mailing-list/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bankingcircle.com/privacy-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://www.bankingcircle.com/newsroom/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bankingcircleconnect.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bankingcircleconnect.com/favicon.ico?v=fd8e405f7369
- group: auth
  href: https://artifacts.apis.io/banking-circle/security/banking-circle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banking-circle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bankingcircle.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.bankingcircle.com/
  reason: no-developer-program
  state: none
created: '2026-12-10'
description: Banking Circle provides a modern financial infrastructure platform enabling businesses to access global payments, foreign exchange, and digital asset services. Founded over a decade ago, it partners with regulated financial institutions to offer tokenised deposits, instant cross‑border payments, and account‑as‑a‑service solutions for fintechs and enterprises worldwide.
image: https://www.bankingcircle.com/wp-content/uploads/2026/05/BankingCircleConnectImage1.png
layout: provider
modified: '2026-12-10'
name: Banking Circle
nav: Providers
network: true
overview: 'Banking Circle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, and Banking.


  Banking Circle''s developer surface includes support, signup flow, documentation, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 16.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 41.1
    operational_transparency: 14.3
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Banking Circle Domain Security
  slug: banking-circle-domain-security
  summary_line: TLSv1.3 · DMARC
slug: banking-circle
tags:
- Company
- Fintech
- Payments
- Banking
website: https://www.bankingcircle.com/
---
