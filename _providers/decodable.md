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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Decodable Agentic Access
  operation_count: 26
  slug: decodable-agentic-access
  summary_line: 26 operations · 17 acting
api_count: 1
apis:
- baseURL: https://<account>.api.decodable.co/v1alpha2
  baseurl_source: declared
  description: Source and sink connectors between Decodable and external systems.
  name: Decodable Connections API
  slug: decodable-connections-api
- baseURL: https://<account>.api.decodable.co/v1alpha2
  baseurl_source: declared
  description: SQL or custom Apache Flink transformations over streams.
  name: Decodable Pipelines API
  slug: decodable-pipelines-api
- baseURL: https://<account>.api.decodable.co/v1alpha2
  baseurl_source: declared
  description: Account-level and control-plane resource endpoints.
  name: Decodable Resources API
  slug: decodable-resources-api
- baseURL: https://<account>.api.decodable.co/v1alpha2
  baseurl_source: declared
  description: Securely stored credentials referenced by connections.
  name: Decodable Secrets API
  slug: decodable-secrets-api
- baseURL: https://<account>.api.decodable.co/v1alpha2
  baseurl_source: declared
  description: Typed, schema-bearing channels that carry records.
  name: Decodable Streams API
  slug: decodable-streams-api
artifact_total: 20
collections:
- collection_type: open
  name: Decodable Control Plane Connections API
  slug: open-decodable-connections-api
- collection_type: open
  name: Decodable Control Plane Connections Pipelines API
  slug: open-decodable-pipelines-api
- collection_type: open
  name: Decodable Control Plane Connections Resources API
  slug: open-decodable-resources-api
- collection_type: open
  name: Decodable Control Plane Connections Secrets API
  slug: open-decodable-secrets-api
- collection_type: open
  name: Decodable Control Plane Connections Streams API
  slug: open-decodable-streams-api
- collection_type: open
  name: Decodable Control Plane API
  slug: open-decodable
common:
- group: other
  href: https://artifacts.apis.io/decodable/capabilities/decodable-capability-edges.yml
  title: Decodable Business Capability Map
  type: CapabilityMap
  url: capabilities/decodable-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/decodable/agentic-access/decodable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/decodable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/decodable/security/decodable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/decodable-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/decodable/security/decodable-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/decodable-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/decodable/security/decodable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decodable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/decodable/authentication/decodable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/decodable-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.decodable.co/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/decodableco
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/decodable
- group: company
  title: ''
  type: Website
  url: https://www.decodable.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.decodable.co
- group: commercial
  href: https://artifacts.apis.io/decodable/plans/decodable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/decodable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/decodable/rate-limits/decodable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/decodable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/decodable/finops/decodable-finops.yml
  title: ''
  type: FinOps
  url: finops/decodable-finops.yml
- group: other
  href: https://artifacts.apis.io/decodable/compliance/decodable-compliance.yml
  title: ''
  type: Attestations
  url: compliance/decodable-compliance.yml
created: '2026-06-21'
description: Decodable is a fully managed stream-processing platform built on Apache Flink and Debezium. It lets teams build real-time data pipelines by connecting sources and sinks, transforming data with SQL or custom Flink jobs, and managing connections, streams, pipelines, and secrets through a REST API, a CLI, and declarative YAML.
finops:
- has_sources: true
  method: generated
  name: Decodable Finops
  primary_unit: ''
  service_category: Analytics
  slug: decodable-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/decodable.png
layout: provider
modified: '2026-06-21'
name: Decodable
nav: Providers
network: true
overview: 'Decodable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Connections API, Pipelines API, Resources API, and 2 more. Tagged areas include Stream Processing, Apache Flink, Debezium, Real-Time Data, and Data Pipeline.


  The Decodable catalog on APIs.io includes 1 Spectral governance ruleset.


  Decodable''s developer surface includes authentication, engineering blog, documentation, and 12 more developer resources.'
plans:
- name: Decodable Plans Pricing
  plan_count: 3
  slug: decodable-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: Decodable Rate Limits
  slug: decodable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Decodable API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: decodable-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.38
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
    contract_quality: 52.5
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 34.4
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
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/decodable/decodable-2026-07-25T211523.png
security:
- kind: authentication
  name: Decodable Authentication
  slug: decodable-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Decodable Domain Security
  slug: decodable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Decodable Vulnerability Disclosure
  slug: decodable-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Decodable Trust Center
  slug: decodable-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: decodable
tags:
- Stream Processing
- Apache Flink
- Debezium
- Real-Time Data
- Data Pipeline
- Change Data Capture
website: https://www.decodable.co
---
