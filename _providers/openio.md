---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: quarter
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Amazon S3-compatible object storage gateway exposed by OpenIO SDS, with an OpenStack Swift-compatible gateway alongside. Self-hosted software, so the API base URL is deployment-specific.
  name: OpenIO SDS S3-Compatible Object Storage API
  slug: openio-sds-s3-compatible-object-storage-api
artifact_total: 3
common:
- group: other
  title: OVHcloud
  type: ParentCompany
  url: https://apis.io/providers/ovh-cloud/
- group: company
  title: ''
  type: Website
  url: https://www.openio.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openio.io/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.openio.io/latest/source/arch-design/s3_compliancy.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.openio.io/latest/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/open-io
- group: auth
  href: https://artifacts.apis.io/openio/authentication/openio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openio-authentication.yml
- group: design
  href: https://artifacts.apis.io/openio/conformance/openio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openio-conformance.yml
- group: build
  href: https://artifacts.apis.io/openio/cli/openio-cli.yml
  title: ''
  type: CLI
  url: cli/openio-cli.yml
- group: build
  href: https://artifacts.apis.io/openio/packages/openio-packages.yml
  title: ''
  type: Packages
  url: packages/openio-packages.yml
- group: build
  href: https://artifacts.apis.io/openio/packages/openio-packages.yml
  title: ''
  type: SDKs
  url: packages/openio-packages.yml
- group: design
  href: https://artifacts.apis.io/openio/lifecycle/openio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openio/conventions/openio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openio-conventions.yml
- group: agent
  href: https://artifacts.apis.io/openio/llms/openio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openio-llms.txt
- group: auth
  href: https://artifacts.apis.io/openio/security/openio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openio-domain-security.yml
created: '2026-07-17'
description: OpenIO SDS is an open-source, software-defined object storage platform for building hyper-scalable, high-performance storage infrastructures. It stores data across commodity hardware and exposes it through an Amazon S3-compatible gateway and an OpenStack Swift-compatible gateway, backed by native RAWX, Conscience, Directory, Container, Content and Account services. Developers integrate via first-party Python, C and Java client libraries and the `openio` command-line interface, or with any standard AWS S3 / Swift SDK and CLI. The S3 gateway supports Signature v2/v4, versioning, lifecycle, CORS, tagging, ACLs and multipart uploads, plus a documented subset of AWS IAM (paid plans). OpenIO was founded as a French storage company backed by Partech and acquired by OVHcloud in 2020; the SDS project remains publicly documented open source.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openio.png
layout: provider
modified: '2026-07-20'
name: OpenIO
nav: Providers
network: true
overview: 'OpenIO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure Saas, Object Storage, S3, and Cloud Storage.


  OpenIO''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 17.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.09
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 17.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpenIO Authentication
  slug: openio-authentication
  summary_line: awsSignature/swiftAuth · 2 schemes
- kind: domain-security
  name: OpenIO Domain Security
  slug: openio-domain-security
  summary_line: no transport/DNS hardening detected
slug: openio
tags:
- Company
- Infrastructure Saas
- Object Storage
- S3
- Cloud Storage
- Open Source
- OpenStack Swift
- Storage
website: https://www.openio.io/
---
