---
access_model:
  confidence: medium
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
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 6
  human_in_the_loop: 2
  name: Temporal Agentic Access
  operation_count: 17
  slug: temporal-io-agentic-access
  summary_line: 17 operations · 6 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The gRPC OperatorService for cluster-level administration - managing custom search attributes (add/remove/list), Nexus endpoints (create/get/update/ delete/list), remote clusters, and namespace deleti
  name: Temporal Operator Service API
  slug: temporal-io-operator-service-api
- description: 'The Temporal Cloud control-plane API (CloudService) for programmatically managing Temporal Cloud resources - namespaces, users, service accounts, API keys, regions, account settings, Nexus endpoints, '
  name: Temporal Cloud Operations API
  slug: temporal-io-cloud-operations-api
- description: Temporal Nexus connects Temporal applications across namespaces and teams via named Nexus endpoints backed by synchronous and asynchronous Nexus operations. Endpoints are registered through the Operat
  name: Temporal Nexus API
  slug: temporal-io-nexus-api
- baseURL: https://docs.temporal.io/references/api-reference
  baseurl_source: declared
  description: Cluster and system information.
  name: Temporal Cluster API
  slug: temporal-io-cluster-api
- baseURL: https://docs.temporal.io/references/api-reference
  baseurl_source: declared
  description: Read namespace metadata (read-only subset over HTTP).
  name: Temporal Namespaces API
  slug: temporal-io-namespaces-api
- baseURL: https://docs.temporal.io/references/api-reference
  baseurl_source: declared
  description: Cancel, terminate, and reset workflow executions.
  name: Temporal Workflow Lifecycle API
  slug: temporal-io-workflow-lifecycle-api
- baseURL: https://docs.temporal.io/references/api-reference
  baseurl_source: declared
  description: Signal, query, and update running workflow executions.
  name: Temporal Workflow Messaging API
  slug: temporal-io-workflow-messaging-api
- baseURL: https://docs.temporal.io/references/api-reference
  baseurl_source: declared
  description: Start, describe, list, count, and read the history of workflow executions.
  name: Temporal Workflows API
  slug: temporal-io-workflows-api
artifact_total: 23
collections:
- collection_type: open
  name: Temporal HTTP Cluster API
  slug: open-temporal-io-cluster-api
- collection_type: open
  name: Temporal HTTP Cluster Namespaces API
  slug: open-temporal-io-namespaces-api
- collection_type: open
  name: Temporal HTTP Cluster Workflow Lifecycle API
  slug: open-temporal-io-workflow-lifecycle-api
- collection_type: open
  name: Temporal HTTP Cluster Workflow Messaging API
  slug: open-temporal-io-workflow-messaging-api
- collection_type: open
  name: Temporal HTTP Cluster Workflows API
  slug: open-temporal-io-workflows-api
- collection_type: open
  name: Temporal HTTP API
  slug: open-temporal-io
common:
- group: agent
  href: https://artifacts.apis.io/temporal-io/agentic-access/temporal-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/temporal-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/temporal-io/security/temporal-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/temporal-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/temporal-io/security/temporal-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/temporal-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/temporal-io/security/temporal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/temporal-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/temporal-io/authentication/temporal-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/temporal-io-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/temporalio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/temporal-technologies
- group: company
  title: ''
  type: Website
  url: https://temporal.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.temporal.io
- group: commercial
  href: https://artifacts.apis.io/temporal-io/plans/temporal-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/temporal-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/temporal-io/rate-limits/temporal-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/temporal-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/temporal-io/finops/temporal-io-finops.yml
  title: ''
  type: FinOps
  url: finops/temporal-io-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://temporal.io/blog/feed.xml
- group: other
  href: https://artifacts.apis.io/temporal-io/compliance/temporal-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/temporal-io-compliance.yml
created: '2026-07-02'
description: 'Temporal is a durable execution platform for orchestrating long-running, fault-tolerant workflows. Its primary API surface is gRPC - the WorkflowService, OperatorService, and (on Temporal Cloud) the Cloud Operations API are defined as protobuf in github.com/temporalio/api and github.com/temporalio/cloud-api. Temporal also ships a first-party HTTP API: a grpc-gateway that maps a REST/JSON subset of the WorkflowService onto paths under /api/v1, for automation and environments where gRPC is impractical. Temporal is open source (MIT) and self-hostable, and is also available as the managed Temporal Cloud.'
finops:
- has_sources: true
  method: generated
  name: Temporal Finops
  primary_unit: ''
  service_category: Compute and Workflow Orchestration
  slug: temporal-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/temporal-io.png
layout: provider
modified: '2026-07-02'
name: Temporal
nav: Providers
network: true
overview: 'Temporal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Cluster API, Namespaces API, Workflow Lifecycle API, and 5 more. Tagged areas include Durable Execution, Workflow Orchestration, gRPC, Workflows, and Open Source.


  The Temporal catalog on APIs.io includes 1 Spectral governance ruleset.


  Temporal''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Temporal Plans Pricing
  plan_count: 5
  slug: temporal-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Temporal Rate Limits
  slug: temporal-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Temporal API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: temporal-io-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 15.1
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.91
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 53.5
    developer_ergonomics: 25.0
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 33.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/temporal-io/temporal-io-2026-09-02T163040.png
security:
- kind: authentication
  name: Temporal Authentication
  slug: temporal-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Temporal Domain Security
  slug: temporal-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Temporal Vulnerability Disclosure
  slug: temporal-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Temporal Trust Center
  slug: temporal-io-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: temporal-io
tags:
- Durable Execution
- Workflow Orchestration
- gRPC
- Workflows
- Open Source
- Temporal Cloud
- Workflow Automation
website: https://temporal.io/
---
