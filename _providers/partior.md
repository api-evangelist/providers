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
- description: API for Partior blockchain settlement network
  name: Partior API
  slug: partior-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/partior/well-known/partior-customer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/partior-customer-security.txt
- group: agent
  href: https://artifacts.apis.io/partior/well-known/partior-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/partior-well-known.yml
- group: other
  href: https://artifacts.apis.io/partior/hosts/partior-hosts.yml
  title: ''
  type: Hosts
  url: hosts/partior-hosts.yml
- group: other
  href: https://artifacts.apis.io/partior/vendors/partior-vendors.yml
  title: ''
  type: Vendors
  url: vendors/partior-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://partior.com/policies/terms-conditions
- group: start
  title: ''
  type: SignUp
  url: https://signin.partior.com/signup?client_id=3tqvcri4helebpmmut553jivl1&redirect_uri=https%3A%2F%2Fdocs.partior.com%2Foauth2%2Fcallback&response_type=code&scope=openid&state=-qstkwxsmpwiFu9KXnZOrAE_GewcQH5n9Q_ITF0fEGs%3A%2F
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://partior.com/policies/privacy-statement
- group: auth
  href: https://artifacts.apis.io/partior/security/partior-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partior-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://partior.com
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found despite public documentation pages.
  evidence:
  - status: 200
    url: https://partior.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Partior is a blockchain-based network providing 24/7 atomic settlement for cross‑border payments and foreign‑exchange. Originating from the MAS‑led Project Ubin, it now offers a unified ledger for institutions, enabling real‑time finality, reduced costs, and regulatory compliance across tokenised instruments.
image: https://cdn.prod.website-files.com/690321e469ba11b8dcc7570a/692669fbcadc46852ec6956f_Homepage%20Open%20Graph%20Preview.png
layout: provider
modified: '2026-12-18'
name: Partior
nav: Providers
network: true
overview: 'Partior is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Payments, Settlement, and Financial Services.


  Partior''s developer surface includes signup flow and 8 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    base: 12.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.98
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Partior Domain Security
  slug: partior-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: partior
tags:
- Blockchain
- Payments
- Settlement
- Financial Services
website: https://partior.com
---
