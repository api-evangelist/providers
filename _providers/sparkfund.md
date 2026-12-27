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
  href: https://artifacts.apis.io/sparkfund/hosts/sparkfund-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sparkfund-hosts.yml
- group: other
  href: https://artifacts.apis.io/sparkfund/vendors/sparkfund-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sparkfund-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sparkfund.com/privacy-policy?hsLang=en
- group: company
  title: ''
  type: Newsroom
  url: https://sparkfund.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SparkFund
- group: auth
  href: https://artifacts.apis.io/sparkfund/security/sparkfund-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparkfund-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparkfund.com
coverage:
  checked: '2026-12-22'
  detail: The provider's website contains no machine‑readable API specification despite public documentation pages.
  evidence:
  - status: 200
    url: https://sparkfund.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Sparkfund is a utility services company that unlocks distributed capacity on the electric grid. Through its Distributed Capacity Procurement (DCP) platform, Sparkfund enables utilities and data centers to procure and manage 1–5 MW of distributed energy resources, improving grid resilience and flexibility. The company offers services such as capacity procurement, spark insights, and resources for energy storage and grid optimization, targeting both utility operators and large energy consumers.
image: https://sparkfund.com/hubfs/Featured%20Website%20Image_Homepage26_.png
layout: provider
modified: '2026-12-22'
name: Sparkfund
nav: Providers
network: true
overview: Sparkfund is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Utility, Energy, Distributed-Grid, Capacity-Procurement, and Data Center.
random_paper: 14
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 7.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.23
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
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
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sparkfund Domain Security
  slug: sparkfund-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sparkfund
tags:
- Utility
- Energy
- Distributed-Grid
- Capacity-Procurement
- Data Center
website: https://sparkfund.com
---
