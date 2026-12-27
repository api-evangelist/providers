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
  - sandbox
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
    error_semantics: derived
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
  score: 4.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The AWS S3-compatible object storage API for Cubbit DS3. Supports bucket create/delete/list, object upload/download/copy/delete, multipart upload, object versioning, object lock (COMPLIANCE and GOVERN
  name: Cubbit DS3 S3-Compatible API
  slug: cubbit-ds3-s3-compatible-api
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.cubbit.io/rss/
- group: auth
  href: https://artifacts.apis.io/cubbit/security/cubbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cubbit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cubbit.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cubbit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cubbit.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cubbit.io/guides/s3-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cubbit.io/getting-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.cubbit.io/support
- group: company
  title: ''
  type: Blog
  url: https://blog.cubbit.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cubbit.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cubbit
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cubbit.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.cubbit.eu/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cubbit.io/legal/ds3-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cubbit.io/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/cubbit/authentication/cubbit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cubbit-authentication.yml
- group: design
  href: https://artifacts.apis.io/cubbit/lifecycle/cubbit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cubbit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cubbit/conventions/cubbit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cubbit-conventions.yml
- group: design
  href: https://artifacts.apis.io/cubbit/errors/cubbit-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cubbit-error-codes.yml
- group: build
  href: https://artifacts.apis.io/cubbit/packages/cubbit-packages.yml
  title: ''
  type: Packages
  url: packages/cubbit-packages.yml
- group: build
  href: https://artifacts.apis.io/cubbit/cli/cubbit-cli.yml
  title: ''
  type: CLI
  url: cli/cubbit-cli.yml
- group: start
  href: https://artifacts.apis.io/cubbit/sandbox/cubbit-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cubbit-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cubbit/data-model/cubbit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cubbit-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cubbit/llms/cubbit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cubbit-llms.txt
- group: design
  href: https://artifacts.apis.io/cubbit/conformance/cubbit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cubbit-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.cubbit.io/legal/certifications
- group: auth
  href: https://artifacts.apis.io/cubbit/security/cubbit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cubbit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cubbit/security/cubbit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cubbit-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cubbit.io/bug-bounty-program
- group: other
  href: https://artifacts.apis.io/cubbit/privacy/cubbit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cubbit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cubbit/compliance/cubbit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cubbit-compliance.yml
created: '2026-07-17'
description: 'Cubbit is a European cloud storage provider offering DS3, a sovereign, geo-distributed, S3-compatible object storage platform. DS3 encrypts (AES-256), fragments, and replicates data across multiple user-selected locations using Reed-Solomon erasure coding, delivering geo-resilience and data sovereignty within Europe. It ships in two forms: DS3 Cloud, a ready-to-use managed geo-redundant object store (TBs to PBs), and DS3 Composer, self-hosted software-defined storage you run on your own hardware (200 TB+). The storage plane exposes an AWS S3-compatible API at https://s3.cubbit.eu (region eu-west-1), authenticated with access key / secret key and AWS Signature Version 4, so existing S3 SDKs, the AWS CLI, rclone, Cyberduck, Veeam and other S3 tooling work unchanged. Cubbit is certified to ISO/IEC 27001, 27017, 27018, 9001, 20000-1 and 22301, and is GDPR- and NIS2-aligned with Italian ACN PA Cloud qualification.'
image: https://cdn.prod.website-files.com/67a4c547ac46cdf433fcc313/67c76518961dec2a8b897c21_og-homepage.webp
layout: provider
modified: '2026-10-06'
name: Cubbit
nav: Providers
network: true
overview: 'Cubbit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Object Storage, Cloud Storage, S3 Compatible, Storage, and Data Sovereignty.


  Cubbit''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 24 more developer resources.'
random_paper: 33
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 36.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.14
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 39.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: nis2
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cubbit/cubbit-2026-07-25T210852.png
security:
- kind: authentication
  name: Cubbit Authentication
  slug: cubbit-authentication
  summary_line: awsSigV4 · 1 scheme
- kind: domain-security
  name: Cubbit Domain Security
  slug: cubbit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cubbit Vulnerability Disclosure
  slug: cubbit-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Cubbit Trust Center
  slug: cubbit-trust-center
  summary_line: ISO/IEC 27001:2022, ISO/IEC 27017:2015, ISO/IEC 27018:2019, ISO 9001:2015, ISO/IEC 20000-1:2018, ISO 22301:2019, ACN PA Cloud Qualification, GDPR, NIS2
slug: cubbit
tags:
- Object Storage
- Cloud Storage
- S3 Compatible
- Storage
- Data Sovereignty
- Geo-Distributed
- Infrastructure
- Company
website: https://cubbit.io/
---
