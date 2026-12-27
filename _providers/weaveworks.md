---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''http://www.weave.works'', ''status'': 302, ''note'': ''declared website redirects to https://ambking1234.dev/?action=register&marketingRef=6788b227da9499f55f6ea745 — a different registrable domain (weave.works -> ambking1234.dev), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: half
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
- group: auth
  href: https://artifacts.apis.io/weaveworks/security/weaveworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weaveworks-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/weaveworks
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gitops.weaveworks.org
- group: build
  href: https://artifacts.apis.io/weaveworks/packages/weaveworks-packages.yml
  title: ''
  type: Packages
  url: packages/weaveworks-packages.yml
- group: build
  href: https://artifacts.apis.io/weaveworks/cli/weaveworks-cli.yml
  title: ''
  type: CLI
  url: cli/weaveworks-cli.yml
- group: design
  href: https://artifacts.apis.io/weaveworks/lifecycle/weaveworks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/weaveworks-lifecycle.yml
created: '2026-07-17'
description: Weaveworks was the cloud-native company that coined the term "GitOps" and built the Weave family of open-source infrastructure tooling — Weave Net (multi-host container networking), Weave Scope (Docker/Kubernetes visualization and monitoring), Weave GitOps, and the widely used eksctl CLI for Amazon EKS. Backed by Accel and GV, the company ceased commercial operations in February 2024 after a planned acquisition fell through. It shipped no hosted REST API or client SDKs; its public surface was open-source Go tooling. Following the shutdown, Flux CD moved to the CNCF (graduated), eksctl transferred to the eksctl-io org jointly maintained with AWS, and the remaining Weave repositories became community-driven under the github.com/weaveworks organization. The former company website (weave.works) has lapsed and now redirects to a parked page.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/weaveworks.png
layout: provider
modified: '2026-07-21'
name: Weaveworks
nav: Providers
network: true
overview: 'Weaveworks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, GitOps, Kubernetes, and Container Networking.


  Weaveworks'' developer surface includes documentation, CLI, and 4 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/weaveworks/weaveworks-2026-09-02T170526.png
security:
- kind: domain-security
  name: Weaveworks Domain Security
  slug: weaveworks-domain-security
  summary_line: TLSv1.3
slug: weaveworks
tags:
- Company
- Developer Tools
- GitOps
- Kubernetes
- Container Networking
- Cloud-Native
- Open Source
- DevOps
- Defunct
---
