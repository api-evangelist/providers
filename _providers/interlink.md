---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 0
common:
- group: company
  title: ''
  type: Website
  url: https://interlink-hq.github.io/interLink/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/interlink-hq/interLink
- group: docs
  title: ''
  type: Documentation
  url: https://interlink-hq.github.io/interLink/docs/intro
created: '2025-01-01'
description: interLink is an abstraction layer that extends the Kubernetes Virtual Kubelet interface, enabling pods to execute on remote resources such as HPC batch systems (SLURM, HTCondor), virtual machines, remote Kubernetes clusters, and serverless platforms. It comprises a Virtual Kubelet that converts pod execution requests into remote API calls and a modular interLink API Server with provider-specific sidecar plugins, with built-in OpenTelemetry observability, TLS/mTLS, and OAuth2 authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/interlink.png
layout: provider
modified: '2026-04-28'
name: Interlink
nav: Providers
network: true
overview: 'Interlink is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include HPC, Kubernetes, Multi-Cluster, Networking, and Virtual Kubelet.


  Interlink''s developer surface includes GitHub presence, documentation, and 1 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.04
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: never_enriched
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/interlink/interlink-2026-06-20T183447.png
slug: interlink
tags:
- HPC
- Kubernetes
- Multi-Cluster
- Networking
- Virtual Kubelet
website: https://interlink-hq.github.io/interLink/
---
