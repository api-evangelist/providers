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
  href: https://artifacts.apis.io/koreconx/hosts/koreconx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koreconx-hosts.yml
- group: other
  href: https://artifacts.apis.io/koreconx/vendors/koreconx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/koreconx-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://kore.inc/koreglossary/trust/
- group: auth
  href: https://artifacts.apis.io/koreconx/security/koreconx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koreconx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kore.inc/
- group: company
  title: ''
  type: Blog
  url: https://kore.inc/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://kore.inc/ecosystem/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kore.inc/kore-terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kore.inc/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://kore.inc/contact
coverage:
  checked: '2026-12-05'
  detail: The provider's documentation site does not expose any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://kore.inc/ecosystem/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: KoreInside provides a comprehensive, compliant infrastructure platform for regulated intermediaries in private capital markets. It offers end‑to‑end solutions for broker‑dealers, transfer agents, real‑estate sponsors, and other market participants, enabling secure transaction processing, settlement, disbursement, and compliance with securities regulations.
image: https://kore.inc/wp-content/uploads/2025/12/thumbnail.png
layout: provider
modified: '2026-12-05'
name: KoreInside
nav: Providers
network: true
overview: 'KoreInside is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Private Markets, Infrastructure, Compliance, and Brokerage.


  KoreInside''s developer surface includes engineering blog, documentation, support, and 7 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 20.6
      score: 12.5
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koreconx/koreconx-2026-12-08T223351.png
security:
- kind: domain-security
  name: KoreInside Domain Security
  slug: koreconx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: koreconx
tags:
- Fintech
- Private Markets
- Infrastructure
- Compliance
- Brokerage
website: https://kore.inc/
---
