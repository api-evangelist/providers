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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/daminion-net/changelog/daminion-net-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/daminion-net-changelog.yml
- group: agent
  href: https://artifacts.apis.io/daminion-net/llms/daminion-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/daminion-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/daminion-net/well-known/daminion-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/daminion-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/daminion-net/hosts/daminion-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/daminion-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/daminion-net/vendors/daminion-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/daminion-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://daminion.net/terms-of-usage/
- group: operate
  title: ''
  type: Support
  url: https://daminion.net/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://daminion.net/privacy-notice/
- group: commercial
  title: ''
  type: Pricing
  url: https://daminion.net/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://daminion.net/articles/news/7-6-release/
- group: operate
  title: ''
  type: ChangeLog
  url: https://daminion.net/whats-new/
- group: auth
  href: https://artifacts.apis.io/daminion-net/security/daminion-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daminion-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://daminion.net/
- group: docs
  title: ''
  type: Documentation
  url: https://daminion.net/daminion-api/
coverage:
  checked: '2026-12-12'
  detail: The provider's documentation page https://daminion.net/daminion-api/ returns HTML but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://daminion.net/daminion-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-12'
description: Daminion is a digital asset management (DAM) platform offering on‑premise, cloud and hybrid solutions. It provides a robust HTTP API with RPC‑style JSON endpoints and content‑upload capabilities, enabling organizations to store, retrieve, organize and share media assets efficiently. The platform emphasizes user‑friendly workflows, secure asset handling, and scalable storage for teams of all sizes.
layout: provider
modified: '2026-12-12'
name: Daminion
nav: Providers
network: true
overview: 'Daminion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Asset Management, Media, and Storage.


  Daminion''s developer surface includes changelog, support, pricing, documentation, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 14.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 44.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Daminion Domain Security
  slug: daminion-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: daminion-net
tags:
- Company
- Digital Asset Management
- Media
- Storage
website: https://daminion.net/
---
