---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: S3-compatible object storage API exposed by each UltiHash cluster (self-hosted or serverless), letting developers use Amazon S3 SDKs and tools (boto3, AWS CLI, s3a) against UltiHash storage; documente
  name: UltiHash S3-compatible API
  slug: ultihash-s3-compatible-api
- baseURL: https://ultihash.io
  baseurl_source: declared
  description: UltiHash API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: UltiHash API
  slug: ultihash-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/ultihash/plans/ultihash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ultihash-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ultihash/rules/ultihash-rules.yml
  title: ''
  type: Spectral
  url: rules/ultihash-rules.yml
- group: design
  href: https://artifacts.apis.io/ultihash/json-ld/ultihash-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ultihash-context.jsonld
- group: design
  href: https://artifacts.apis.io/ultihash/vocabulary/ultihash-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ultihash-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ultihash/data-model/ultihash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ultihash-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ultihash/changelog/ultihash-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ultihash-changelog.yml
- group: design
  href: https://artifacts.apis.io/ultihash/conventions/ultihash-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ultihash-conventions.yml
- group: start
  href: https://artifacts.apis.io/ultihash/sandbox/ultihash-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ultihash-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ultihash.io/security
- group: auth
  href: https://artifacts.apis.io/ultihash/authentication/ultihash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ultihash-authentication.yml
- group: design
  href: https://artifacts.apis.io/ultihash/lifecycle/ultihash-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ultihash-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ultihash/conformance/ultihash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ultihash-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ultihash/llms/ultihash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ultihash-llms.txt
- group: agent
  href: https://artifacts.apis.io/ultihash/mcp/ultihash-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ultihash-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ultihash/well-known/ultihash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ultihash-well-known.yml
- group: other
  href: https://artifacts.apis.io/ultihash/hosts/ultihash-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ultihash-hosts.yml
- group: build
  href: https://artifacts.apis.io/ultihash/integrations/ultihash-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ultihash-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ultihash/vendors/ultihash-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ultihash-vendors.yml
- group: build
  href: https://artifacts.apis.io/ultihash/packages/ultihash-packages.yml
  title: ''
  type: SDKs
  url: packages/ultihash-packages.yml
- group: build
  href: https://artifacts.apis.io/ultihash/packages/ultihash-packages.yml
  title: ''
  type: Packages
  url: packages/ultihash-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.ultihash.io/login
- group: auth
  href: https://artifacts.apis.io/ultihash/security/ultihash-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ultihash-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ultihash/security/ultihash-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ultihash-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ultihash/security/ultihash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ultihash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ultihash.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ultihash.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ultihash.io/operations/s3-compatible-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ultihash.io/installation/test-with-docker
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.ultihash.io/reference/changelog/core-image
- group: company
  title: ''
  type: Blog
  url: https://www.ultihash.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ultihash.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.ultihash.io/contact
- group: operate
  title: ''
  type: Community
  url: https://discord.com/invite/udjUjWDFKa
- group: operate
  title: ''
  type: StatusPage
  url: https://ultihash.github.io/public-services-health/
- group: auth
  title: ''
  type: Security
  url: https://www.ultihash.io/security
- group: company
  title: ''
  type: About
  url: https://www.ultihash.io/company
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UltiHash
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ultihash.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ultihash.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ultihash
- group: other
  title: ''
  type: X
  url: https://x.com/ultihash
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@UltiHash
created: '2026-12-24'
description: UltiHash (UltiHash GmbH, Berlin) builds lightning-fast object storage for AI workloads. Its storage engine uses built-in byte-level deduplication and parity-based erasure coding to cut storage costs without sacrificing speed, exposes an S3-compatible API, and is offered both self-hosted (including via AWS Marketplace) and as a serverless service on Hetzner Cloud, for building data lakehouses and AI data infrastructure in the cloud and on-premises.
image: https://cdn.prod.website-files.com/63d6aca49010ac629c2c5622/66faa36dcafaa94a29351bb9_UltiHash%20logo%202024%20(black%20lambda)%20PNG.png
json_schemas:
- name: PostGetLandscapeImagesRequest
  property_count: 1
  slug: ultihash-post-get-landscape-images-request
- name: PutConnectorsS3SinkConnectorConfigRequest
  property_count: 15
  slug: ultihash-put-connectors-s3-sink-connector-config-request
- name: PutMavenIoConfluentKafkaConnectS31071KafkaConnectS31071JarRe
  property_count: 15
  slug: ultihash-put-maven-io-confluent-kafka-connect-s31071-kafka-connect-s31071-jar-re
jsonld:
- class_count: 3
  name: Ultihash Context
  property_count: 16
  slug: ultihash-context
layout: provider
mcp_servers:
- description: Hosted GitBook documentation MCP server advertised by UltiHash in its llms.txt ("Agents can also search and read this documentation through its MCP server"). It exposes search/read access to the UltiH
  name: UltiHash documentation MCP Server
  slug: ultihash-documentation-mcp-server
modified: '2026-12-24'
name: UltiHash
nav: Providers
network: true
overview: 'UltiHash is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Object Storage, S3 Compatible, Artificial Intelligence, and Data Lakehouse.


  The UltiHash catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UltiHash''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 35 more developer resources.'
plans:
- name: UltiHash Plans Pricing
  plan_count: 14
  slug: ultihash-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: UltiHash Rate Limits
  slug: ultihash-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: UltiHash API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: ultihash-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 49.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.57
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 25.4
    developer_ergonomics: 60.5
    discoverability: 66.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: UltiHash Authentication
  slug: ultihash-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: UltiHash Domain Security
  slug: ultihash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UltiHash Vulnerability Disclosure
  slug: ultihash-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: UltiHash Trust Center
  slug: ultihash-trust-center
  summary_line: SOC 2, GDPR
slug: ultihash
tags:
- Company
- Object Storage
- S3 Compatible
- Artificial Intelligence
- Data Lakehouse
- Deduplication
- Storage
- Self-Hosted
website: https://www.ultihash.io/
---
