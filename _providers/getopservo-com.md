---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Opservo API
  name: Opservo API
  slug: opservo-api
- baseURL: https://api.getopservo.com
  baseurl_source: declared
  description: 'Opservo API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Opservo API
  slug: getopservo-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/getopservo-com/capabilities/getopservo-com-capability-edges.yml
  title: Opservo Business Capability Map
  type: CapabilityMap
  url: capabilities/getopservo-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/getopservo-com/plans/getopservo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getopservo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getopservo-com/rules/getopservo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getopservo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getopservo-com/json-ld/getopservo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getopservo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getopservo-com/vocabulary/getopservo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getopservo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getopservo-com/data-model/getopservo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getopservo-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getopservo.com/security
- group: auth
  href: https://artifacts.apis.io/getopservo-com/authentication/getopservo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getopservo-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/getopservo-com/conformance/getopservo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getopservo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getopservo-com/llms/getopservo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getopservo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getopservo-com/well-known/getopservo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getopservo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getopservo-com/hosts/getopservo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getopservo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getopservo-com/vendors/getopservo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getopservo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getopservo.com/terms
- group: operate
  title: ''
  type: Support
  url: https://getopservo.com/support
- group: auth
  title: ''
  type: Security
  url: https://getopservo.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://getopservo.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getopservo.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getopservo.com/pricing
- group: start
  title: ''
  type: Login
  url: https://getopservo.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.getopservo.com/demo
- group: operate
  title: ''
  type: ChangeLog
  url: https://getopservo.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://getopservo.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.getopservo.com/
- group: auth
  href: https://artifacts.apis.io/getopservo-com/security/getopservo-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getopservo-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getopservo-com/security/getopservo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getopservo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getopservo.com/
coverage:
  checked: '2026-11-10'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://getopservo.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Opservo provides an AI-powered operations platform that monitors Linux servers, automatically detects performance issues, and suggests or applies fixes. It offers a 30‑second install with no configuration required, delivering real‑time insights and remediation for system administrators and SREs. The service combines telemetry, anomaly detection, and automated remediation to keep infrastructure healthy without manual intervention.
image: https://getopservo.com/opengraph-image?b7fe767b2c7ef0b0
json_schemas:
- name: PostApiV1AgentsIdDeployRequest
  property_count: 1
  slug: getopservo-com-post-api-v1-agents-id-deploy-request
- name: PostApiV1MetricsQueryRequest
  property_count: 3
  slug: getopservo-com-post-api-v1-metrics-query-request
- name: PostApiV2SeriesRequest
  property_count: 1
  slug: getopservo-com-post-api-v2-series-request
jsonld:
- class_count: 3
  name: Getopservo Com Context
  property_count: 5
  slug: getopservo-com-context
layout: provider
modified: '2026-11-10'
name: Opservo
nav: Providers
network: true
overview: 'Opservo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Linux, Monitoring, Automation, and Company.


  The Opservo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Opservo''s developer surface includes authentication, support, pricing, changelog, engineering blog, documentation, and 21 more developer resources.'
plans:
- name: Opservo Plans Pricing
  plan_count: 3
  slug: getopservo-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Opservo API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: getopservo-com-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 42.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.66
  coverage:
    artifact_dirs: 22
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 28.6
  previous_composite: 44.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getopservo-com/getopservo-com-2026-12-08T212141.png
security:
- kind: authentication
  name: Opservo Authentication
  slug: getopservo-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Opservo Domain Security
  slug: getopservo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Opservo Trust Center
  slug: getopservo-com-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA
slug: getopservo-com
tags:
- Artificial Intelligence
- Linux
- Monitoring
- Automation
- Company
website: https://getopservo.com/
---
