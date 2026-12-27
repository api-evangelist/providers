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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API referenced on the company website, but no machine‑readable contract was found.
  name: Salmon API
  slug: salmon-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/salmon/llms/salmon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salmon-llms.txt
- group: agent
  href: https://artifacts.apis.io/salmon/well-known/salmon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salmon-well-known.yml
- group: other
  href: https://artifacts.apis.io/salmon/hosts/salmon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/salmon-hosts.yml
- group: other
  href: https://artifacts.apis.io/salmon/vendors/salmon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/salmon-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://salmon.ph/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://salmon.ph/help
- group: auth
  title: ''
  type: Security
  url: https://salmon.ph/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://salmon.ph/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://salmon.ph/news
- group: start
  title: ''
  type: Login
  url: https://salmon.ph/login
- group: company
  title: ''
  type: Blog
  url: https://salmon.ph/blog
- group: auth
  href: https://artifacts.apis.io/salmon/security/salmon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salmon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salmon.ph
coverage:
  checked: '2026-12-14'
  detail: Company website provides public pages but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was discovered.
  evidence:
  - status: 200
    url: https://salmon.ph
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: 'Salmon is a company surfaced via the API Evangelist harvest backlog (source: secondary-market-caplight) and added to the network as a stub for full-pipeline profiling.'
image: https://cdn.salmon.ph/m/ps/a0a1baa2f634afe0b742238b2f639d95470aed5f0205b41d003807c259850b18.png
layout: provider
modified: '2026-12-14'
name: Salmon
nav: Providers
network: true
overview: 'Salmon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Loans, Credit Line, Savings, Digital Banking, and Merchant Financing.


  Salmon''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 20.4
      score: 13.9
      weight: 0.15
    base: 14.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.99
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Salmon Domain Security
  slug: salmon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: salmon
tags:
- Loans
- Credit Line
- Savings
- Digital Banking
- Merchant Financing
- Time Deposit
website: https://salmon.ph
---
