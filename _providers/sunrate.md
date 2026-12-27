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
- description: Sunrate provides Open APIs for payments and financial services as described on their developer portal.
  name: Sunrate Open API
  slug: sunrate-open-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/sunrate/vendors/sunrate-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sunrate-vendors.yml
- group: agent
  href: https://artifacts.apis.io/sunrate/llms/sunrate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sunrate-llms.txt
- group: other
  href: https://artifacts.apis.io/sunrate/hosts/sunrate-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sunrate-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sunrate.com/user-terms-and-policies/terms-conditions-for-sunrate-welcome-rewards-3q23/
- group: operate
  title: ''
  type: Support
  url: https://help.sunrate.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.sunrate.com/newsroom/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.sunrate.com/developer/open-api/
- group: company
  title: ''
  type: Blog
  url: https://www.sunrate.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sunrate.com/
- group: auth
  href: https://artifacts.apis.io/sunrate/security/sunrate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunrate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sunrate.com
coverage:
  checked: '2026-12-22'
  detail: Developer portal pages are rendered via JavaScript, preventing machine-readable spec extraction.
  evidence:
  - status: 200
    url: https://www.sunrate.com/developer/open-api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-22'
description: Sunrate provides a global payment and treasury management platform that enables businesses to make international payments, issue multi‑currency cards, collect payments locally, and accept digital payments. The service includes transactional foreign‑exchange, risk‑management tools, and APIs for currency conversion, payment execution, and account management, serving companies of all sizes worldwide.
image: https://oss-img.sunrate.com/common/img/logo/logo-og.png
layout: provider
modified: '2026-12-22'
name: Sunrate
nav: Providers
network: true
overview: 'Sunrate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Treasury Management, International Payments, B2B Payments, and Cards.


  Sunrate''s developer surface includes support, engineering blog, documentation, and 8 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 19.5
      score: 6.4
      weight: 0.15
    base: 13.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sunrate Domain Security
  slug: sunrate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sunrate
tags:
- Payments
- Treasury Management
- International Payments
- B2B Payments
- Cards
- Foreign Exchange
- Acquiring
website: https://www.sunrate.com
---
