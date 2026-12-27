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
- description: Digital payments platform API
  name: ipaymy API
  slug: ipaymy-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ipaymy/llms/ipaymy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ipaymy-llms.txt
- group: auth
  href: https://artifacts.apis.io/ipaymy/well-known/ipaymy-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ipaymy-help-security.txt
- group: agent
  href: https://artifacts.apis.io/ipaymy/well-known/ipaymy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ipaymy-well-known.yml
- group: other
  href: https://artifacts.apis.io/ipaymy/hosts/ipaymy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ipaymy-hosts.yml
- group: other
  href: https://artifacts.apis.io/ipaymy/vendors/ipaymy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ipaymy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ipaymy.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.ipaymy.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ipaymy.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://sg.ipaymy.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.ipaymy.com/
- group: auth
  href: https://artifacts.apis.io/ipaymy/security/ipaymy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipaymy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ipaymy.com/
coverage:
  checked: '2026-12-04'
  detail: API documentation requires login to access the OpenAPI spec.
  evidence:
  - status: 401
    url: https://api-docs.ipaymy.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-04'
description: ipaymy Technologies Pte. Ltd. provides a digital payments platform enabling enterprises, SMEs and individuals to pay and be paid with credit cards, offering cash‑flow financing, rewards and cross‑border payments. Founded in 2016 in Singapore, the company operates across Singapore, Malaysia, Hong Kong and Australia, and is regulated as a Major Payment Institution by the Monetary Authority of Singapore (MAS).
image: https://cdn.prod.website-files.com/67b2d93be92afcd435493358/681054b11634f5c4d908e2f3_ipaymy%20logo.png
layout: provider
modified: '2026-12-04'
name: ipaymy
nav: Providers
network: true
overview: 'ipaymy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Business Payments, Credit Card Payments, Working Capital, and Supplier Onboarding.


  ipaymy''s developer surface includes support, documentation, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 17.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ipaymy/ipaymy-2026-12-08T221206.png
security:
- kind: domain-security
  name: ipaymy Domain Security
  slug: ipaymy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ipaymy
tags:
- Payments
- Business Payments
- Credit Card Payments
- Working Capital
- Supplier Onboarding
- Cross-Border Payments
- Rewards
website: https://ipaymy.com/
---
