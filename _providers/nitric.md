---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://nitric.io/docs/apis
  baseurl_source: declared
  description: SDK resource for declaring HTTP APIs and routes in code. Nitric provisions the API gateway (e.g. AWS API Gateway, GCP API Gateway, Azure API Management) and wires routes to your handlers. This is a fr
  name: Nitric API Resource
  slug: nitric-api-resource
- baseURL: https://nitric.io/docs/schedules
  baseurl_source: declared
  description: SDK resource for declaring time-based and cron schedules in code. Nitric provisions the underlying scheduler in your target cloud and triggers your handler on the defined cadence. Framework primitive,
  name: Nitric Schedule Resource
  slug: nitric-schedule-resource
- baseURL: https://nitric.io/docs/queues
  baseurl_source: declared
  description: SDK resource for declaring durable message queues for batch and deferred processing. Nitric maps it to a cloud queue service (e.g. AWS SQS) with enqueue and dequeue semantics. Framework primitive, not
  name: Nitric Queue Resource
  slug: nitric-queue-resource
- baseURL: https://nitric.io/docs/messaging
  baseurl_source: declared
  description: SDK resource for declaring publish/subscribe topics for event-driven architectures. Nitric provisions the cloud pub/sub service (e.g. AWS SNS, GCP Pub/Sub) and wires subscribers to handlers. Framework
  name: Nitric Topic Resource
  slug: nitric-topic-resource
- baseURL: https://nitric.io/docs/storage
  baseurl_source: declared
  description: SDK resource for declaring object/file storage buckets with read, write, delete, signed URLs, and bucket-event triggers. Nitric maps it to cloud storage (e.g. AWS S3, GCS, Azure Blob). Framework primi
  name: Nitric Bucket Resource
  slug: nitric-bucket-resource
- baseURL: https://nitric.io/docs/keyvalue
  baseurl_source: declared
  description: SDK resource for declaring key-value stores with get, set, delete, and query operations. Nitric maps it to a cloud key-value service (e.g. AWS DynamoDB). Framework primitive, not a hosted API.
  name: Nitric Key-Value Resource
  slug: nitric-keyvalue-resource
- baseURL: https://nitric.io/docs/secrets
  baseurl_source: declared
  description: SDK resource for declaring and accessing secrets with versioning. Nitric maps it to a cloud secrets manager (e.g. AWS Secrets Manager). Framework primitive, not a hosted API.
  name: Nitric Secret Resource
  slug: nitric-secret-resource
- baseURL: https://nitric.io/docs/websockets
  baseurl_source: declared
  description: SDK resource for declaring realtime bidirectional websocket endpoints with connect, disconnect, and message handlers. Nitric provisions the cloud websocket service. Framework primitive, not a hosted A
  name: Nitric Websocket Resource
  slug: nitric-websocket-resource
- baseURL: https://nitric.io/docs/sql
  baseurl_source: declared
  description: SDK resource for declaring managed relational (Postgres) databases with migrations. Nitric provisions the cloud database (e.g. AWS RDS, GCP Cloud SQL). Framework primitive, not a hosted API.
  name: Nitric SQL Database Resource
  slug: nitric-sql-resource
- baseURL: https://nitric.io/docs/reference/cli
  baseurl_source: declared
  description: The Nitric command-line tool (nitric new, nitric start, nitric stack new, nitric up, nitric down) that scaffolds projects, runs local emulation with a dashboard, and deploys or tears down infrastructu
  name: Nitric CLI
  slug: nitric-cli
- baseURL: https://nitric.io/docs/providers
  baseurl_source: declared
  description: Pluggable provider implementations that translate declared Nitric resources into cloud infrastructure on AWS, Google Cloud, or Azure using Pulumi (direct deploy) or Terraform (generated config). Custo
  name: Nitric Provider Plugins
  slug: nitric-provider-plugins
artifact_total: 16
collections:
- collection_type: open
  name: Nitric Framework
  slug: open-nitric
common:
- group: auth
  href: https://artifacts.apis.io/nitric/security/nitric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nitric-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nitrictech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nitric
- group: company
  title: ''
  type: Website
  url: https://nitric.io/
- group: docs
  title: ''
  type: Documentation
  url: https://nitric.io/docs
- group: commercial
  href: https://artifacts.apis.io/nitric/plans/nitric-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nitric-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nitric/rate-limits/nitric-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nitric-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nitric/finops/nitric-finops.yml
  title: ''
  type: FinOps
  url: finops/nitric-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nitrictech/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nitrictech/sugabots
created: '2026-06-20'
description: Nitric is an open-source cloud framework and infrastructure-from-code SDK plus CLI for building cloud applications in TypeScript, Python, Go, or Dart. You declare resources - APIs, schedules, queues, topics, buckets, key-value stores, secrets, and websockets - directly in your application code, and Nitric provisions them across AWS, Google Cloud, or Azure via pluggable Pulumi or Terraform providers. Nitric is a framework / IaC tool, not a hosted REST API - the APIs you build are deployed to your own cloud.
finops:
- has_sources: true
  method: generated
  name: Nitric Finops
  primary_unit: ''
  service_category: Developer Tools and Infrastructure
  slug: nitric-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nitric.png
layout: provider
modified: '2026-06-20'
name: Nitric
nav: Providers
network: true
overview: 'Nitric publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including API Resource, Schedule Resource, Queue Resource, and 8 more. Tagged areas include Infrastructure from Code, Cloud Framework, SDK, CLI, and Serverless.


  Nitric''s developer surface includes documentation and 9 more developer resources.'
plans:
- name: Nitric Plans Pricing
  plan_count: 2
  slug: nitric-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Nitric Rate Limits
  slug: nitric-rate-limits
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 22.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.4
  coverage:
    artifact_dirs: 12
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 22.6
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 20.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/nitric/nitric-2026-06-20T190332.png
security:
- kind: domain-security
  name: Nitric Domain Security
  slug: nitric-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nitric
tags:
- Infrastructure from Code
- Cloud Framework
- SDK
- CLI
- Serverless
- Multi-Cloud
website: https://nitric.io/
---
