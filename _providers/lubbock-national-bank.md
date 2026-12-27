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
  href: https://artifacts.apis.io/lubbock-national-bank/hosts/lubbock-national-bank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lubbock-national-bank-hosts.yml
- group: other
  href: https://artifacts.apis.io/lubbock-national-bank/vendors/lubbock-national-bank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lubbock-national-bank-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lubbocknational.com/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lubbocknational.com/privacy-policy.html
- group: auth
  href: https://artifacts.apis.io/lubbock-national-bank/security/lubbock-national-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lubbock-national-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lubbocknational.com/
coverage:
  checked: '2026-12-06'
  detail: No OpenAPI or other machine-readable contract found on the provider's website.
  evidence:
  - status: 404
    url: https://www.lubbocknational.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Lubbock National Bank is a family-owned community bank serving the Texas Panhandle and West Texas for over 130 years. It offers personal and business banking services, including checking, savings, loans, credit cards, and digital banking tools. The bank emphasizes local ownership, low fees, and customer-focused service, with a commitment to the Lubbock community and surrounding areas.
layout: provider
modified: '2026-12-06'
name: Lubbock National Bank
nav: Providers
network: true
overview: Lubbock National Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Consumer Banking, Business Banking, Loans, Credit Cards, and Treasury Management.
random_paper: 14
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.11
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lubbock-national-bank/lubbock-national-bank-2026-12-08T225442.png
security:
- kind: domain-security
  name: Lubbock National Bank Domain Security
  slug: lubbock-national-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lubbock-national-bank
tags:
- Consumer Banking
- Business Banking
- Loans
- Credit Cards
- Treasury Management
- Digital Banking
- Mortgage
- Wealth Management
website: https://www.lubbocknational.com/
---
