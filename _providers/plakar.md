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
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 16.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: http://plakar.io/posts/
- group: company
  title: ''
  type: BlogRSS
  url: http://plakar.io/posts/index.xml
- group: company
  title: ''
  type: Website
  url: http://plakar.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://plakar.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://plakar.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://plakar.io/docs/community/v1.1.0/quickstart/first-backup
- group: company
  title: ''
  type: Blog
  url: https://plakar.io/posts
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PlakarKorp
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/uuegtnF2Q5
- group: operate
  title: ''
  type: StatusPage
  url: https://status.plakar.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plakar.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plakar.io/legal-notice/
- group: auth
  href: https://artifacts.apis.io/plakar/security/plakar-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plakar-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.plakar.io
- group: auth
  href: https://artifacts.apis.io/plakar/security/plakar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plakar-domain-security.yml
- group: build
  href: https://artifacts.apis.io/plakar/packages/plakar-packages.yml
  title: ''
  type: Packages
  url: packages/plakar-packages.yml
- group: build
  href: https://artifacts.apis.io/plakar/packages/plakar-packages.yml
  title: ''
  type: SDKs
  url: packages/plakar-packages.yml
- group: build
  href: https://artifacts.apis.io/plakar/cli/plakar-cli.yml
  title: ''
  type: CLI
  url: cli/plakar-cli.yml
- group: other
  href: https://artifacts.apis.io/plakar/grpc/plakar-connectors.proto
  title: ''
  type: Protobuf
  url: grpc/plakar-connectors.proto
- group: design
  href: https://artifacts.apis.io/plakar/conformance/plakar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plakar-conformance.yml
- group: design
  href: https://artifacts.apis.io/plakar/lifecycle/plakar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plakar-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/plakar/changelog/plakar-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/plakar-changelog.yml
- group: agent
  href: https://artifacts.apis.io/plakar/llms/plakar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plakar-llms.txt
- group: commercial
  href: https://artifacts.apis.io/plakar/terms/plakar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plakar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plakar/privacy/plakar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plakar-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/plakar/data-license/plakar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plakar-data-license.yml
created: '2026-07-17'
description: Plakar is an open-source, end-to-end encrypted, deduplicated backup and restore platform powered by Kloset, an immutable data store engine. It encrypts and deduplicates data at the source before it leaves your system (encryption keys stay in your own secret manager), stores it in a non-proprietary format on S3-compatible, cloud, or local backends, and supports immutable object-lock backups for zero-trust data protection. Plakar ships a CLI and built-in web UI, an official Go SDK (go-kloset-sdk), and a proto3 gRPC connector protocol for building custom importers, exporters, and storage backends. Sources include PostgreSQL, MySQL/MariaDB, Kubernetes, Proxmox, VMware vSphere, S3, SFTP, and many cloud drives. The commercial self-hosted Plakar Control Plane adds organization-wide scheduling, SLA management, and centralized administration. Backed by Seedcamp.
image: https://plakar.io/branding/
layout: provider
modified: '2026-10-06'
name: Plakar
nav: Providers
network: true
overview: 'Plakar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Backup, Data Protection, Disaster Recovery, and Open Source.


  Plakar''s developer surface includes engineering blog, documentation, getting-started guide, support, CLI, changelog, and 20 more developer resources.'
random_paper: 35
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 37.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.58
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 53.5
    discoverability: 55.4
    operational_transparency: 31.0
  previous_composite: 38.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plakar/plakar-2026-09-02T151356.png
security:
- kind: domain-security
  name: Plakar Domain Security
  slug: plakar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Plakar Trust Center
  slug: plakar-trust-center
  summary_line: ISO 27001
slug: plakar
tags:
- Company
- Backup
- Data Protection
- Disaster Recovery
- Open Source
- Encryption
- Deduplication
- Storage
- CLI
- gRPC
- Go SDK
- Kubernetes
website: http://plakar.io
---
