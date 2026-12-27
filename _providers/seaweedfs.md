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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: gRPC services exposed by SeaweedFS cluster components (Seaweed master, VolumeServer, SeaweedFiler, SeaweedS3, SeaweedIdentityAccessManagement, SeaweedMessaging broker and agent, mount, worker and plug
  name: SeaweedFS gRPC API
  slug: seaweedfs-grpc
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/seaweedfs/hosts/seaweedfs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seaweedfs-hosts.yml
- group: other
  href: https://artifacts.apis.io/seaweedfs/vendors/seaweedfs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seaweedfs-vendors.yml
- group: build
  href: https://artifacts.apis.io/seaweedfs/packages/seaweedfs-packages.yml
  title: ''
  type: SDKs
  url: packages/seaweedfs-packages.yml
- group: build
  href: https://artifacts.apis.io/seaweedfs/packages/seaweedfs-packages.yml
  title: ''
  type: Packages
  url: packages/seaweedfs-packages.yml
- group: auth
  href: https://artifacts.apis.io/seaweedfs/security/seaweedfs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seaweedfs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seaweedfs.com
- group: docs
  title: ''
  type: Documentation
  url: https://seaweedfs.com/docs/deploy/
- group: start
  title: ''
  type: GettingStarted
  url: https://seaweedfs.com/docs/deploy/
- group: docs
  title: ''
  type: APIReference
  url: https://seaweedfs.com/docs/reference/ec_repair/
- group: company
  title: ''
  type: Blog
  url: https://seaweedfs.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seaweedfs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/seaweedfs/seaweedfs
- group: commercial
  title: ''
  type: Pricing
  url: https://seaweedfs.com/docs/pricing/
- group: operate
  title: ''
  type: Support
  url: https://seaweedfs.com/docs/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seaweedfs.com/docs/terms/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/seaweedfs/seaweedfs/releases
- group: commercial
  href: https://artifacts.apis.io/seaweedfs/terms/seaweedfs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seaweedfs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seaweedfs/eligibility/seaweedfs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seaweedfs-eligibility.yml
created: '2026-10-13'
description: SeaweedFS is a distributed file system and S3-compatible object store, open source at github.com/seaweedfs/seaweedfs with an Enterprise edition sold at seaweedfs.com (data recovery, self-healing storage, erasure coding automation, point-in-time recovery, support plans). Its components - master, volume, filer, S3 gateway, IAM and message-queue broker - talk over published gRPC services (179 RPCs across 14 .proto files) alongside HTTP and S3 interfaces documented in the project wiki.
layout: provider
modified: '2026-10-13'
name: SeaweedFS
nav: Providers
network: true
overview: 'SeaweedFS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Object Storage, Distributed File System, S3 Compatible, and gRPC.


  SeaweedFS''s developer surface includes documentation, getting-started guide, API reference, engineering blog, pricing, support, changelog, and 11 more developer resources.'
random_paper: 31
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 27.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 37.2
    discoverability: 62.5
    operational_transparency: 19.0
  previous_composite: 26.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seaweedfs/seaweedfs-2026-11-03T142922.png
security:
- kind: domain-security
  name: SeaweedFS Domain Security
  slug: seaweedfs-domain-security
  summary_line: TLSv1.3
slug: seaweedfs
tags:
- Company
- Object Storage
- Distributed File System
- S3 Compatible
- gRPC
- Open Source
- Storage
website: https://seaweedfs.com
---
