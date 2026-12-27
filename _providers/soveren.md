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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Soveren Agentic Access
  operation_count: 18
  slug: soveren-agentic-access
  summary_line: 18 operations
api_count: 1
apis:
- baseURL: https://api.soveren.io
  baseurl_source: declared
  description: The Assets API from Soveren — 4 operation(s) for assets.
  name: Soveren Assets API
  slug: soveren-assets-api
- baseURL: https://api.soveren.io
  baseurl_source: declared
  description: The Data Types API from Soveren — 1 operation(s) for data types.
  name: Soveren Data Types API
  slug: soveren-data-types-api
- baseURL: https://api.soveren.io
  baseurl_source: declared
  description: The Endpoints API from Soveren — 2 operation(s) for endpoints.
  name: Soveren Endpoints API
  slug: soveren-endpoints-api
- baseURL: https://api.soveren.io
  baseurl_source: declared
  description: The Kafka API from Soveren — 4 operation(s) for kafka.
  name: Soveren Kafka API
  slug: soveren-kafka-api
- baseURL: https://api.soveren.io
  baseurl_source: declared
  description: The S3 API from Soveren — 2 operation(s) for s3.
  name: Soveren S3 API
  slug: soveren-s3-api
- baseURL: https://api.soveren.io
  baseurl_source: declared
  description: The SQL DB API from Soveren — 5 operation(s) for sql db.
  name: Soveren SQL DB API
  slug: soveren-sql-db-api
artifact_total: 20
asyncapis:
- description: Soveren delivers data-security events to a subscriber endpoint via outbound webhooks. Soveren POSTs an event object to a URL configured in the app under Integrations - Webhook. When a signing token is
  name: Soveren Events (Webhooks)
  slug: soveren-events-asyncapi
- description: ''
  name: Soveren Webhooks
  slug: soveren-webhooks
collections:
- collection_type: open
  name: Soveren Object Assets API
  slug: open-soveren-assets-api
- collection_type: open
  name: Soveren Object Assets Data Types API
  slug: open-soveren-data-types-api
- collection_type: open
  name: Soveren Object Assets Endpoints API
  slug: open-soveren-endpoints-api
- collection_type: open
  name: Soveren Object Assets Kafka API
  slug: open-soveren-kafka-api
- collection_type: open
  name: Soveren Object Assets S3 API
  slug: open-soveren-s3-api
- collection_type: open
  name: Soveren Object Assets SQL DB API
  slug: open-soveren-sql-db-api
common:
- group: other
  href: https://artifacts.apis.io/soveren/capabilities/soveren-capability-edges.yml
  title: Soveren Business Capability Map
  type: CapabilityMap
  url: capabilities/soveren-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://soveren.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.soveren.io/en/stable/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.soveren.io/en/stable/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.soveren.io/en/stable/integration/api/ref/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.soveren.io/en/stable/
- group: company
  title: ''
  type: Blog
  url: https://soveren.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.soveren.io/sign-up
- group: operate
  title: ''
  type: Support
  url: https://soveren.io/get-a-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soveren.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assets.website-files.com/60ebf6ae3b0fe3c5e739324f/60ebf6ae3b0fe306a53933ce_Soveren_Website_Terms_of_Use_20102020.pdf
- group: docs
  href: https://artifacts.apis.io/soveren/openapi/_original/soveren-object-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/soveren-object-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/soveren/asyncapi/soveren-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/soveren-events-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/soveren/asyncapi/soveren-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/soveren-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/soveren/authentication/soveren-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soveren-authentication.yml
- group: design
  href: https://artifacts.apis.io/soveren/conventions/soveren-conventions.yml
  title: ''
  type: Conventions
  url: conventions/soveren-conventions.yml
- group: design
  href: https://artifacts.apis.io/soveren/errors/soveren-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/soveren-problem-types.yml
- group: design
  href: https://artifacts.apis.io/soveren/data-model/soveren-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soveren-data-model.yml
- group: design
  href: https://artifacts.apis.io/soveren/conformance/soveren-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soveren-conformance.yml
- group: design
  href: https://artifacts.apis.io/soveren/lifecycle/soveren-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/soveren-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/soveren/mcp/soveren-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/soveren-mcp.yml
- group: agent
  href: https://artifacts.apis.io/soveren/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/soveren/agentic-access/soveren-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soveren-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/soveren/llms/soveren-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soveren-llms.txt
- group: other
  href: https://artifacts.apis.io/soveren/overlays/soveren-object-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/soveren-object-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/soveren/security/soveren-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soveren-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/soveren/terms/soveren-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/soveren-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/soveren/eligibility/soveren-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/soveren-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/soveren/data-license/soveren-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/soveren-data-license.yml
created: '2026-07-17'
description: Soveren is a unified Data Security Posture Management (DSPM) and Data Detection and Response (DDR) platform that delivers real-time data observability for Kubernetes and cloud environments. It combines at-rest data detection with eBPF-based network traffic analysis to discover sensitive assets, map the data flows between services, detect misconfigurations (public or unencrypted S3 buckets, unencrypted RDS/network), and audit compliance posture against PCI DSS, GDPR, and CPRA. Soveren exposes a read-only Object API over the discovered inventory and an outbound webhook event surface for automation. A portfolio company of Northzone.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/soveren.png
layout: provider
modified: '2026-07-21'
name: Soveren
nav: Providers
network: true
overview: 'Soveren publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Assets API, Data Types API, Endpoints API, and 3 more. Tagged areas include Company, Infra Devtools, Data Security, DSPM, and DDR.


  The Soveren catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Soveren''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, support, authentication, and 22 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Soveren API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: soveren-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 42.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.85
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 60.4
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/soveren/soveren-2026-08-17T082012.png
security:
- kind: authentication
  name: Soveren Authentication
  slug: soveren-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Soveren Domain Security
  slug: soveren-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Audit S3, Kafka, and SQL data stores
  slug: soveren-audit-datastores
  url: https://artifacts.apis.io/soveren/skills/soveren-audit-datastores.md
- name: Inventory sensitive data across the environment
  slug: soveren-inventory-sensitive-data
  url: https://artifacts.apis.io/soveren/skills/soveren-inventory-sensitive-data.md
slug: soveren
tags:
- Company
- Infra Devtools
- Data Security
- DSPM
- DDR
- Privacy
- Kubernetes
- Compliance
- Security
website: https://soveren.io
---
