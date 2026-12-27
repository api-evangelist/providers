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
  type: Blog
  url: https://deblock.com/en/press
- group: auth
  href: https://artifacts.apis.io/deblock/security/deblock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deblock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deblock.com
- group: start
  title: ''
  type: SignUp
  url: https://deblock.com/en-FR/download
- group: start
  title: ''
  type: Login
  url: https://app.deblock.com/en
- group: commercial
  title: ''
  type: Pricing
  url: https://deblock.com/en-FR/pricing-plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deblock.com/en-FR/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deblock.com/en-FR/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://deblock.com/en-FR/frequently-asked-questions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deblockapp
- group: operate
  title: ''
  type: StatusPage
  url: https://status.deblock.com/
- group: design
  href: https://artifacts.apis.io/deblock/lifecycle/deblock-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deblock-lifecycle.yml
created: '2026-07-17'
description: Deblock is a fintech company offering a hybrid financial app that combines a fully licensed current account with a French IBAN and a Visa debit card alongside a self-custodial (non-custodial) crypto wallet, so customers hold their own private keys while spending fiat and crypto in everyday life. Founded by former Revolut and Ledger team members and registered with France's AMF as a digital-asset service provider, Deblock lets users buy, sell and swap crypto through an integrated exchange, earn interest on their current account balance, and round spare change up into Bitcoin. Its consumer product is delivered as a mobile app under the tagline "Own Your Money"; Deblock does not currently publish a public developer API, portal, or documentation. This profile was added to the API Evangelist network from the Speedinvest venture portfolio.
image: https://deblock.com/favicon.png
layout: provider
modified: '2026-10-06'
name: Deblock
nav: Providers
network: true
overview: 'Deblock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Neobank, and Cryptocurrency.


  Deblock''s developer surface includes engineering blog, signup flow, pricing, support, and 8 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 20.4
      score: 9.6
      weight: 0.15
    base: 15.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.31
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deblock/deblock-2026-07-25T211519.png
security:
- kind: domain-security
  name: Deblock Domain Security
  slug: deblock-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: deblock
tags:
- Company
- Fintech
- Banking
- Neobank
- Cryptocurrency
- Digital Wallet
- Self-Custody
- Payments
- Visa Card
- IBAN
- Exchange
website: https://deblock.com
---
