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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.creditacceptance.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.creditacceptance.com/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.creditacceptance.com/blog/dealer/working-with-self-employed-car-buyers
- group: other
  href: https://artifacts.apis.io/credit-acceptance/hosts/credit-acceptance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/credit-acceptance-hosts.yml
- group: other
  href: https://artifacts.apis.io/credit-acceptance/vendors/credit-acceptance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/credit-acceptance-vendors.yml
- group: auth
  href: https://artifacts.apis.io/credit-acceptance/security/credit-acceptance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credit-acceptance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://creditacceptance.com/
- group: company
  title: ''
  type: About
  url: https://www.creditacceptance.com/about
coverage:
  checked: '2026-11-16'
  detail: Credit Acceptance provides auto financing services and does not expose a public API.
  evidence:
  - status: 200
    url: https://www.creditacceptance.com/
  reason: not-a-software-company
  state: none
created: '2026-11-16'
description: Credit Acceptance, founded in 1972, provides auto financing solutions for consumers with less‑than‑perfect credit, partnering with dealers across the United States. The company offers pre‑qualification tools, online applications, and a range of loan products to help customers purchase vehicles. Their platform integrates with dealer systems to streamline approvals and supports ongoing payment management through a customer portal.
image: https://www.creditacceptance.com/media_129b202d6a601dcb67cf950fb66fc7a6dbd34751f.png?width=1200&format=pjpg&optimize=medium
layout: provider
modified: '2026-11-16'
name: Credit Acceptance
nav: Providers
network: true
overview: 'Credit Acceptance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Auto, Subprime, Lending, and Dealers.


  Credit Acceptance''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Credit Acceptance Domain Security
  slug: credit-acceptance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: credit-acceptance
tags:
- Finance
- Auto
- Subprime
- Lending
- Dealers
website: https://creditacceptance.com/
---
