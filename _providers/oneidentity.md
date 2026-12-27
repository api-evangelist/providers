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
- description: API documentation is available at the provider's docs site.
  name: One Identity API
  slug: one-identity-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/oneidentity/hosts/oneidentity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oneidentity-hosts.yml
- group: other
  href: https://artifacts.apis.io/oneidentity/vendors/oneidentity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oneidentity-vendors.yml
- group: build
  href: https://artifacts.apis.io/oneidentity/packages/oneidentity-packages.yml
  title: ''
  type: SDKs
  url: packages/oneidentity-packages.yml
- group: build
  href: https://artifacts.apis.io/oneidentity/packages/oneidentity-packages.yml
  title: ''
  type: Packages
  url: packages/oneidentity-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.oneidentity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oneidentity.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OneIdentity
- group: auth
  href: https://artifacts.apis.io/oneidentity/security/oneidentity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneidentity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oneidentity.com
- group: other
  href: https://artifacts.apis.io/oneidentity/compliance/oneidentity-compliance.yml
  title: ''
  type: Attestations
  url: compliance/oneidentity-compliance.yml
coverage:
  checked: '2026-10-04'
  detail: Docs site returns only a JavaScript shell with no machine‑readable OpenAPI spec.
  evidence:
  - status: 202
    url: https://docs.oneidentity.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-03'
description: 'One Identity is a company surfaced via the API Evangelist harvest backlog (source: gartner-mq) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-03'
name: One Identity
nav: Providers
network: true
overview: 'One Identity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  One Identity''s developer surface includes documentation and 9 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 10.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.23
  coverage:
    artifact_dirs: 10
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 42.9
    operational_transparency: 4.8
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oneidentity/oneidentity-2026-11-03T140615.png
security:
- kind: domain-security
  name: One Identity Domain Security
  slug: oneidentity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oneidentity
tags:
- Company
website: https://www.oneidentity.com
---
