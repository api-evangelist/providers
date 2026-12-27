---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: KEDA Agentic Access
  operation_count: 1
  slug: keda-agentic-access
  summary_line: 1 operation
api_count: 5
apis:
- baseURL_template: http://{host}:{port}
  baseurl_source: spec_template
  description: External metrics API server that exposes event-driven metrics from configured scalers to the Kubernetes Horizontal Pod Autoscaler. It implements the Kubernetes external metrics API interface, allowing
  name: KEDA Metrics API
  slug: keda-metrics-api
- description: The ScaledObject custom resource defines the mapping between an event source and a Kubernetes Deployment, StatefulSet, or custom resource that should be scaled based on event metrics. It specifies tri
  name: KEDA ScaledObject API
  slug: keda-scaled-object-api
- description: 'The ScaledJob custom resource defines the mapping between an event source and Kubernetes Jobs that should be created in response to events. Unlike ScaledObject, ScaledJob creates new Job instances to '
  name: KEDA ScaledJob API
  slug: keda-scaled-job-api
- description: The TriggerAuthentication and ClusterTriggerAuthentication custom resources define authentication parameters for KEDA trigger scalers, allowing credentials to be sourced from Kubernetes Secrets, envir
  name: KEDA TriggerAuthentication API
  slug: keda-trigger-authentication-api
- description: 'The CloudEventSource and ClusterCloudEventSource custom resources define HTTP or Azure Event Grid destinations where KEDA delivers CloudEvents when scaling events occur. Events follow the CloudEvents '
  name: KEDA CloudEventSource API
  slug: keda-cloud-event-source-api
artifact_total: 18
asyncapis:
- description: 'KEDA emits CloudEvents to configured HTTP or Azure Event Grid destinations when scaling events occur. The CloudEventSource and ClusterCloudEventSource custom resources define the destination endpoint '
  name: KEDA CloudEvent Source
  slug: keda-cloud-events-asyncapi
collections:
- collection_type: open
  name: KEDA Metrics API
  slug: open-keda-metrics-api
common:
- group: commercial
  href: https://artifacts.apis.io/keda/plans/keda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keda-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/keda/rate-limits/keda-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/keda-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/keda/finops/keda-finops.yml
  title: ''
  type: FinOps
  url: finops/keda-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/kedacore/keda/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/kedacore/keda/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/kedacore/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/kedacore/keda/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/kedacore/keda/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/keda/agentic-access/keda-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keda-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/keda/security/keda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keda-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/keda/authentication/keda-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keda-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://keda.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://keda.sh/docs/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://keda.sh/docs/latest/deploy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kedacore
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/kedacore/keda
- group: company
  title: ''
  type: Blog
  url: https://keda.sh/blog/
- group: operate
  title: ''
  type: Community
  url: https://keda.sh/community/
- group: operate
  title: ''
  type: Slack
  url: https://kubernetes.slack.com/archives/CKZJ36A5D
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/kedacore/keda/blob/main/CHANGELOG.md
- group: auth
  title: ''
  type: Security
  url: https://github.com/kedacore/keda/blob/main/SECURITY.md
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/keda
- group: design
  href: https://artifacts.apis.io/keda/keda-context.jsonld
  title: ''
  type: JSONLD
  url: keda-context.jsonld
- group: design
  href: https://artifacts.apis.io/keda/json-ld/keda-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keda-context.jsonld
- group: docs
  href: https://artifacts.apis.io/keda/json-schema/keda-scaled-object-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/keda-scaled-object-schema.json
- group: docs
  href: https://artifacts.apis.io/keda/json-schema/keda-cloud-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/keda-cloud-event-schema.json
- group: commercial
  href: https://artifacts.apis.io/keda/terms/keda-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/keda-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/keda/data-license/keda-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/keda-data-license.yml
created: '2025-01-01'
description: KEDA (Kubernetes Event Driven Autoscaling) is a CNCF graduated application autoscaler that drives scaling of any container in Kubernetes based on the number of events needing to be processed. It extends Kubernetes with custom resources for defining scaling behavior and supports over 50 built-in scalers for event sources including Kafka, RabbitMQ, AWS SQS, Azure Service Bus, and Prometheus.
finops:
- has_sources: true
  method: generated
  name: KEDA Finops
  primary_unit: ''
  service_category: Open-Source Kubernetes Autoscaling
  slug: keda-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keda.png
json_schemas:
- name: KEDA CloudEvent
  property_count: 8
  slug: keda-cloud-event
- name: KEDA ScaledObject
  property_count: 5
  slug: keda-scaled-object
jsonld:
- class_count: 0
  name: Keda Context
  property_count: 27
  slug: keda-context
layout: provider
modified: '2026-05-19'
name: KEDA
nav: Providers
network: true
overview: 'KEDA is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Metrics API, CloudEventSource API, and 3 more. Tagged areas include Auto-Scaling, CNCF, Event-Driven, Graduated, and Kubernetes.


  The KEDA catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  KEDA''s developer surface includes authentication, documentation, getting-started guide, engineering blog, changelog, Stack Overflow tag, and 22 more developer resources.'
plans:
- name: KEDA Plans Pricing
  plan_count: 1
  slug: keda-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: KEDA Rate Limits
  slug: keda-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: KEDA — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: keda-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: KEDA — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: keda-jsonschema-spectral-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    - against: base
      contribution: 5.85
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 41.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.63
  coverage:
    artifact_dirs: 23
    catalog_earned: 60.5
    catalog_earned_first_party: 0.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 71.5
    developer_ergonomics: 46.5
    discoverability: 62.5
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 100.0
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/keda/keda-2026-06-20T183939.png
security:
- kind: authentication
  name: KEDA Authentication
  slug: keda-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: KEDA Domain Security
  slug: keda-domain-security
  summary_line: TLSv1.3 · HSTS
slug: keda
tags:
- Auto-Scaling
- CNCF
- Event-Driven
- Graduated
- Kubernetes
- Cloud-Native
website: https://keda.sh/
---
