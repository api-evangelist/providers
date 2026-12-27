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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/wallethub/hosts/wallethub-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wallethub-hosts.yml
- group: other
  href: https://artifacts.apis.io/wallethub/vendors/wallethub-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wallethub-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://wallethub.com/media/
- group: auth
  href: https://artifacts.apis.io/wallethub/security/wallethub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wallethub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wallethub.com/
- group: company
  title: ''
  type: About
  url: https://wallethub.com/about
- group: operate
  title: ''
  type: Support
  url: https://wallethub.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://wallethub.com/edu
- group: start
  title: ''
  type: SignUp
  url: https://wallethub.com/join
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wallethub.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wallethub.com/terms/privacy
coverage:
  checked: '2026-12-24'
  detail: WalletHub (Evolution Finance, Inc.) publishes no developer portal, API docs or machine-readable contract; wallethub.com/developers and /developer return 404, robots.txt names no API paths, and pre-flight contract discovery found no OpenAPI, AsyncAPI, GraphQL or MCP surface on wallethub.com.
  evidence:
  - status: 200
    url: https://wallethub.com/
  - status: 404
    url: https://wallethub.com/developers
  - status: 404
    url: https://wallethub.com/developer
  - status: 200
    url: https://wallethub.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: WalletHub is a US personal-finance website and app operated by Evolution Finance, Inc. (dba WalletHub). It helps consumers compare credit cards, personal loans, insurance and other financial products with in-depth information and reviews, and offers free credit scores, credit reports and credit monitoring plus money-management tools and editorial studies and surveys (WalletNews). No public developer API or developer portal is published on wallethub.com.
image: https://cdn.wallethub.com/images/homepage/WalletHub-From-Free-Credit-Scores-to-Top-WalletFitness_V12a57a4_.png
layout: provider
modified: '2026-12-24'
name: WalletHub
nav: Providers
network: true
overview: 'WalletHub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Finance, Credit Cards, Credit Score, and Loans.


  WalletHub''s developer surface includes support, engineering blog, signup flow, and 8 more developer resources.'
plans:
- name: WalletHub Plans Pricing
  plan_count: 0
  slug: wallethub-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: WalletHub Rate Limits
  slug: wallethub-rate-limits
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 19.5
      score: 11.9
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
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
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WalletHub Domain Security
  slug: wallethub-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: wallethub
tags:
- Company
- Personal Finance
- Credit Cards
- Credit Score
- Loans
- Financial Comparison
- Consumer Finance
website: https://wallethub.com/
---
