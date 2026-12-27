---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 28.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: S3-compatible object storage REST API implementing Amazon S3 bucket and object operations (put/get/list/delete objects, multipart uploads, versioning, object locking, lifecycle, replication), authenti
  name: MinIO S3-Compatible API
  slug: minio-s3-compatible-api
- description: 'Administrative API (madmin) for managing MinIO/AIStor clusters: users, groups, canned and IAM policies, service accounts, healing, cluster info, configuration, and service restart.'
  name: MinIO Admin API
  slug: minio-admin-api
artifact_total: 10
asyncapis:
- description: ''
  name: Minio Bucket Notifications Webhooks
  slug: minio-bucket-notifications-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/minio/plans/minio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/minio-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.min.io/blog
- group: company
  title: ''
  type: Website
  url: https://www.min.io/
- group: auth
  href: https://artifacts.apis.io/minio/security/minio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/minio-trust-center.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://min.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://min.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://min.io/product/s3-compatibility
- group: start
  title: ''
  type: GettingStarted
  url: https://min.io/docs/minio/linux/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/minio
- group: company
  title: ''
  type: Blog
  url: https://blog.min.io
- group: commercial
  title: ''
  type: Pricing
  url: https://min.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://subnet.min.io
- group: start
  title: ''
  type: SignUp
  url: https://subnet.min.io/login
- group: build
  href: https://artifacts.apis.io/minio/packages/minio-packages.yml
  title: ''
  type: Packages
  url: packages/minio-packages.yml
- group: build
  href: https://artifacts.apis.io/minio/packages/minio-packages.yml
  title: ''
  type: SDKs
  url: packages/minio-packages.yml
- group: build
  href: https://artifacts.apis.io/minio/cli/minio-cli.yml
  title: ''
  type: CLI
  url: cli/minio-cli.yml
- group: agent
  href: https://artifacts.apis.io/minio/mcp/minio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/minio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/minio/llms/minio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minio-llms.txt
- group: agent
  href: https://artifacts.apis.io/minio/well-known/minio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/minio-well-known.yml
- group: auth
  href: https://artifacts.apis.io/minio/authentication/minio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/minio-authentication.yml
- group: design
  href: https://artifacts.apis.io/minio/conventions/minio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/minio-conventions.yml
- group: design
  href: https://artifacts.apis.io/minio/conformance/minio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/minio-conformance.yml
- group: design
  href: https://artifacts.apis.io/minio/errors/minio-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/minio-error-codes.yml
- group: design
  href: https://artifacts.apis.io/minio/lifecycle/minio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/minio-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/minio/changelog/minio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/minio-changelog.yml
- group: start
  href: https://artifacts.apis.io/minio/sandbox/minio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/minio-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/minio/security/minio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/minio/security/minio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/minio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/minio/security/minio-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/minio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/minio/security/minio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/minio-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.min.io/
- group: design
  href: https://artifacts.apis.io/minio/asyncapi/minio-bucket-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/minio-bucket-notifications-webhooks.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.min.io/legal/aistor-free-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.min.io/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/minio/terms/minio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/minio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/minio/privacy/minio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/minio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/minio/eligibility/minio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/minio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/minio/data-license/minio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/minio-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/minio/skills
created: '2026-07-17'
description: MinIO is a high-performance, S3-compatible object storage system built for large-scale AI, analytics, and cloud-native data infrastructure. Its API is a drop-in implementation of the Amazon S3 REST API (bucket and object operations, multipart uploads, versioning, object locking / WORM retention, lifecycle policies, replication, and encryption), authenticated with AWS Signature Version 4 using access-key/secret-key pairs. Alongside the S3 data API, MinIO ships an Admin API (madmin) for cluster, user, policy, and service management. It is distributed as open-source software and as the commercial AIStor product, deployed on Kubernetes via an operator and Helm charts, and driven through first-party SDKs for Go, Python, Java, JavaScript, .NET, C++, and Rust plus the `mc` command-line client.
finops:
- has_sources: true
  method: derived
  name: MinIO Finops
  primary_unit: ''
  service_category: ''
  slug: minio-finops
  template: true
image: https://github.com/minio.png
layout: provider
mcp_servers:
- description: Official Model Context Protocol server for interacting with MinIO / AIStor object stores. Ships as a container image; runs read-only by default and gates write, delete, and admin operations behind exp
  name: MinIO MCP Server
  slug: aistor
modified: '2026-10-06'
name: MinIO
nav: Providers
network: true
overview: 'MinIO is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Object Storage, Storage, S3 Compatible, Cloud-Native, and Kubernetes.


  The MinIO catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  MinIO''s developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, support, signup flow, and 32 more developer resources.'
plans:
- name: MinIO Plans Pricing
  plan_count: 4
  slug: minio-plans-pricing
random_paper: 20
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 55.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.32
  coverage:
    artifact_dirs: 29
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 78.4
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 58.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/minio/minio-2026-08-07T172955.png
security:
- kind: authentication
  name: MinIO Authentication
  slug: minio-authentication
  summary_line: signature-v4/sts/ldap/oidc · 4 schemes
- kind: domain-security
  name: MinIO Domain Security
  slug: minio-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MinIO Vulnerability Disclosure
  slug: minio-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: MinIO Trust Center
  slug: minio-trust-center
  summary_line: ISO 27001
slug: minio
tags:
- Object Storage
- Storage
- S3 Compatible
- Cloud-Native
- Kubernetes
- Data Infrastructure
- AI Storage
- Company
website: https://www.min.io/
---
