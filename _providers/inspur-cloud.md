---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 18
apis:
- description: 'REST API for Inspur Cloud''s elastic compute service: create, start, stop, reboot, resize, rebuild and delete cloud servers, manage private images, security-group membership, attached volumes, SSH key '
  name: Inspur Cloud Elastic Cloud Server (ECS) API
  slug: inspur-cloud-elastic-cloud-server-ecs-api
- description: REST API for Inspur Cloud's bare-metal cloud physical host service — list, start, stop, reboot and inspect dedicated physical servers. 14 documented operations.
  name: Inspur Cloud Physical Server (CPS) API
  slug: inspur-cloud-physical-server-cps-api
- description: REST API for Inspur Cloud block storage — create, extend, renew, attach, detach and delete cloud disks, plus backup creation, restore, statistics and backup strategy management. 52 documented operatio
  name: Inspur Cloud Elastic Block Storage (EBS) API
  slug: inspur-cloud-elastic-block-storage-ebs-api
- description: REST API for Inspur Cloud's cloud backup service, covering backup jobs, restore and backup policy operations. 10 documented operations.
  name: Inspur Cloud Backup Service (CBS) API
  slug: inspur-cloud-backup-service-cbs-api
- description: REST API for Inspur Cloud software-defined networking — create and manage VPCs, subnets, route tables, routes, security groups and security-group rules. 26 documented operations.
  name: Inspur Cloud Virtual Private Cloud (VPC) API
  slug: inspur-cloud-virtual-private-cloud-vpc-api
- description: REST API for elastic public IP addresses, shared bandwidth packages and the IPv6 translation service — create, bind, unbind, resize bandwidth, renew and release. 27 documented operations.
  name: Inspur Cloud Elastic IP (EIP) API
  slug: inspur-cloud-elastic-ip-eip-api
- description: REST API for the IPv6 translation service that fronts IPv4 resources with IPv6 addresses. 6 documented operations, served from the EIP host.
  name: Inspur Cloud IPv6 Translation Service (IPTS) API
  slug: inspur-cloud-ipv6-translation-service-ipts-api
- description: 'REST API for Inspur Cloud load balancing: load balancer, listener, backend server group, certificate and forwarding-strategy management, plus EIP binding. 40 documented operations. The reference does '
  name: Inspur Cloud Server Load Balancer (SLB) API
  slug: inspur-cloud-server-load-balancer-slb-api
- description: REST API for Inspur Cloud identity — services and resource-type discovery, policy CRUD and attach/detach, user and user-group management, MFA/TOTP binding, and access-key management. 59 documented ope
  name: Inspur Cloud Identity and Access Management (IAM) API
  slug: inspur-cloud-identity-and-access-management-iam-api
- description: REST API for Inspur Cloud's managed MySQL relational database service — instance lifecycle, instance classes, database and account management, backup, restore and instance monitoring. 57 documented op
  name: Inspur Cloud RDS for MySQL API
  slug: inspur-cloud-rds-for-mysql-api
- description: 'S3-compatible REST API for Inspur Cloud object storage: ListBuckets, PutBucket, HeadBucket, DeleteBucket, bucket ACL/lifecycle/CORS/versioning/encryption/ website/custom-domain configuration, and obje'
  name: Inspur Cloud Object Storage Service (OSS) API
  slug: inspur-cloud-object-storage-service-oss-api
- description: REST API for Inspur Cloud's managed time-series database — instance lifecycle, parameter configuration, data write and query, OpenTSDB-compatible endpoints, HBase service and Ambari operations. 67 doc
  name: Inspur Cloud Time Series Database (TSDB) API
  slug: inspur-cloud-time-series-database-tsdb-api
- description: REST API for Inspur Cloud's Kubernetes container engine — application and instance management, service mesh (VirtualService) discovery, service gateway routes, cluster create/delete/scale, node and na
  name: Inspur Cloud Container Engine (ICE/CKS) API
  slug: inspur-cloud-container-engine-icecks-api
- description: REST API for Inspur Cloud blockchain-as-a-service instance management — name checking, instance listing, instance detail and deletion. 5 documented operations.
  name: Inspur Cloud Blockchain Service (IBaaS) API
  slug: inspur-cloud-blockchain-service-ibaas-api
- description: REST API for Inspur Cloud's consortium blockchain service — instance management and renewal orders. 6 documented operations.
  name: Inspur Cloud Consortium Chain Service (ACS) API
  slug: inspur-cloud-consortium-chain-service-acs-api
- description: REST API for Inspur Cloud's IBot intelligent assistant — POST /qa/bot/sdk/talk for a conversation turn, /qa/bot/sdk/similarities for a similar-question list and /qa/bot/sdk/media for media files. 4 do
  name: Inspur Cloud IBot Conversational AI API
  slug: inspur-cloud-ibot-conversational-ai-api
- description: Cloud-side and device-side API for the Inspur Cloud IoT platform, with an MQTT device protocol, device dynamic registration and a C device SDK built on mbedTLS.
  name: Inspur Cloud IoT Platform API
  slug: inspur-cloud-iot-platform-api
- description: Inspur Cloud's API Gateway product, which lets customers publish their own APIs with Swagger import/export, traffic control, circuit breaking, anti-replay, IAM AK/SK and token auth plugins, mock and f
  name: Inspur Cloud API Gateway (APIG)
  slug: inspur-cloud-api-gateway-apig
artifact_total: 23
common:
- group: company
  title: ''
  type: Website
  url: https://cloud.inspur.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console1.cloud.inspur.com/document/
- group: docs
  title: ''
  type: Documentation
  url: https://console1.cloud.inspur.com/document/
- group: docs
  title: ''
  type: APIReference
  url: https://console1.cloud.inspur.com/document/ecs/5-API/5.1-1-api-overview.html
- group: start
  title: ''
  type: GettingStarted
  url: https://console1.cloud.inspur.com/document/ecs/3-quickstart.html
- group: operate
  title: ''
  type: Support
  url: https://cloud.inspur.com/support/index.html
- group: company
  title: ''
  type: Blog
  url: https://cloud.inspur.com/about-inspurcloud/about-us/news/index.html
- group: start
  title: ''
  type: SignUp
  url: https://console1.cloud.inspur.com/
- group: start
  title: ''
  type: Login
  url: https://console1.cloud.inspur.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://console1.cloud.inspur.com/document/declaration/protocol/client/client.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloud.inspur.com/privacy-policy/index.html
- group: commercial
  title: ''
  type: Pricing
  url: https://console1.cloud.inspur.com/document/ecs/2-product-pricing.html
- group: build
  href: https://artifacts.apis.io/inspur-cloud/packages/inspur-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/inspur-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/inspur-cloud/packages/inspur-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/inspur-cloud-packages.yml
- group: auth
  href: https://artifacts.apis.io/inspur-cloud/authentication/inspur-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inspur-cloud-authentication.yml
- group: design
  href: https://artifacts.apis.io/inspur-cloud/conventions/inspur-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inspur-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/inspur-cloud/errors/inspur-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inspur-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inspur-cloud/lifecycle/inspur-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/inspur-cloud-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/inspur-cloud/changelog/inspur-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/inspur-cloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/inspur-cloud/conformance/inspur-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inspur-cloud-conformance.yml
- group: auth
  href: https://artifacts.apis.io/inspur-cloud/security/inspur-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inspur-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/inspur-cloud/security/inspur-cloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inspur-cloud-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.inspur.com/lcjtww/2312126/2432763/index.html
- group: design
  href: https://artifacts.apis.io/inspur-cloud/data-model/inspur-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inspur-cloud-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/inspur-cloud/plans/inspur-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inspur-cloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/inspur-cloud/rate-limits/inspur-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inspur-cloud-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/inspur-cloud/mcp/inspur-cloud-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/inspur-cloud-mcp.yml
- group: agent
  href: https://artifacts.apis.io/inspur-cloud/llms/inspur-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inspur-cloud-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenInspur
- group: commercial
  href: https://artifacts.apis.io/inspur-cloud/terms/inspur-cloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/inspur-cloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/inspur-cloud/privacy/inspur-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inspur-cloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/inspur-cloud/eligibility/inspur-cloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/inspur-cloud-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/inspur-cloud/data-license/inspur-cloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/inspur-cloud-data-license.yml
created: '2026-08-23'
description: 'Inspur Cloud (浪潮云) is the public-cloud arm of the Chinese IT conglomerate Inspur Group, operating from cloud.inspur.com across the cn-north-3 (华北三), cn-south-1 (华南一) and cn-east-1 (华东一) regions. It publishes a broad IaaS/PaaS catalog — 94 products documented in its GitBook help centre — of which at least 16 ship a public HTTP API reference covering elastic compute (ECS), bare metal (CPS), block storage (EBS), backup (CBS), VPC networking, elastic IP, load balancing, IAM, RDS for MySQL, time-series database, container engine, blockchain and an S3-compatible object storage service (OSS). APIs are authenticated with an AK/SK request signature (x-secret-id / x-sign / x-time / x-random headers) or an IAM-issued bearer token. No OpenAPI, AsyncAPI or other machine-readable contract is published: the entire surface is hand-written HTML reference documentation in Simplified Chinese.'
image: https://cloud.inspur.com/cn/template/images/favicon.svg
layout: provider
modified: '2026-08-23'
name: Inspur Cloud
nav: Providers
network: true
overview: 'Inspur Cloud is listed with 18 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Infrastructure, Compute, Storage, and Networking.


  Inspur Cloud''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, pricing, and 26 more developer resources.'
plans:
- name: Inspur Cloud Plans Pricing
  plan_count: 0
  slug: inspur-cloud-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Inspur Cloud Rate Limits
  slug: inspur-cloud-rate-limits
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 31.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.27
  coverage:
    artifact_dirs: 23
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 62.5
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 33.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inspur-cloud/inspur-cloud-2026-09-02T150016.png
security:
- kind: authentication
  name: Inspur Cloud Authentication
  slug: inspur-cloud-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Inspur Cloud Domain Security
  slug: inspur-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Inspur Cloud Vulnerability Disclosure
  slug: inspur-cloud-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: inspur-cloud
tags:
- Cloud
- Infrastructure
- Compute
- Storage
- Networking
- Object Storage
- Identity
- Database
- Containers
- IoT
- Blockchain
- China
- Company
website: https://cloud.inspur.com/
---
