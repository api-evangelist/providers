---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: Zot Agentic Access
  operation_count: 25
  slug: zot-agentic-access
  summary_line: 25 operations · 13 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Blobs API from Zot — 3 operation(s) for blobs.
  name: Zot Blobs API
  slug: zot-blobs-api
- description: The Catalog API from Zot — 1 operation(s) for catalog.
  name: Zot Catalog API
  slug: zot-catalog-api
- description: The Manifests API from Zot — 1 operation(s) for manifests.
  name: Zot Manifests API
  slug: zot-manifests-api
- description: The Oci API from Zot — 1 operation(s) for oci.
  name: Zot Oci API
  slug: zot-oci-api
- description: The Open Container Initiative Distribution Specification API from Zot — 1 operation(s) for open container initiative distribution specification.
  name: Zot Open Container Initiative Distribution Specification API
  slug: zot-open-container-initiative-distribution-specification-api
- description: The Referrers API from Zot — 1 operation(s) for referrers.
  name: Zot Referrers API
  slug: zot-referrers-api
- description: The Tags API from Zot — 1 operation(s) for tags.
  name: Zot Tags API
  slug: zot-tags-api
- description: The Zot API from Zot — 6 operation(s) for zot.
  name: Zot API
  slug: zot-zot-api
artifact_total: 22
collections:
- collection_type: open
  name: Open Container Initiative Distribution Specification Blobs API
  slug: open-zot-blobs-api
- collection_type: open
  name: Open Container Initiative Distribution Specification Blobs Catalog API
  slug: open-zot-catalog-api
- collection_type: open
  name: Open Container Initiative Distribution Specification Blobs Manifests API
  slug: open-zot-manifests-api
- collection_type: open
  name: Open Container Initiative Distribution Specification Blobs Oci API
  slug: open-zot-oci-api
- collection_type: open
  name: Blobs Open Container Initiative Distribution Specification API
  slug: open-zot-open-container-initiative-distribution-specification-api
- collection_type: open
  name: Open Container Initiative Distribution Specification Blobs Referrers API
  slug: open-zot-referrers-api
- collection_type: open
  name: Open Container Initiative Distribution Specification Blobs Tags API
  slug: open-zot-tags-api
- collection_type: open
  name: Open Container Initiative Distribution Specification Blobs Zot API
  slug: open-zot-zot-api
- collection_type: open
  name: Open Container Initiative Distribution Specification
  slug: open-zot
common:
- group: commercial
  href: https://artifacts.apis.io/zot/plans/zot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zot/rate-limits/zot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zot/finops/zot-finops.yml
  title: ''
  type: FinOps
  url: finops/zot-finops.yml
- group: agent
  href: https://artifacts.apis.io/zot/agentic-access/zot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zot-agentic-access.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/project-zot
created: '2025'
description: A decentralized communication protocol and platform for federated social networking, enabling secure and private content sharing across distributed servers.
finops:
- has_sources: false
  method: generated
  name: Zot Finops
  primary_unit: ''
  service_category: API
  slug: zot-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zot.png
layout: provider
modified: '2026-09-16'
name: Zot
nav: Providers
network: true
overview: 'Zot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Blobs API, Catalog API, Manifests API, and 5 more. Tagged areas include Decentralized, Federation, Privacy, and Social Network.


  The Zot catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: Zot Plans Pricing
  plan_count: 1
  slug: zot-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Zot Rate Limits
  slug: zot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Zot API Rules
  rule_count: 52
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 7
  slug: zot-rules
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 18.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.65
  coverage:
    artifact_dirs: 17
    catalog_earned: 25.5
    catalog_earned_first_party: 0.0
    catalog_gap: 89.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 47.4
    developer_ergonomics: 0.0
    discoverability: 30.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 15.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zot/zot-2026-06-20T201959.png
slug: zot
tags:
- Decentralized
- Federation
- Privacy
- Social Network
website: https://zotlabs.org
---
