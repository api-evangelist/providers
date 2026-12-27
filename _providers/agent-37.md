---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    error_semantics: false
    event_surface_described: verified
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
  score: 21.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for managing and interacting with AI agents on the Agent 37 platform.
  name: Agents API
  slug: agents-api
- baseURL: https://api.agent37.com
  baseurl_source: declared
  description: Agent 37 API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: Agent 37 API
  slug: agent-37-api
artifact_total: 15
asyncapis:
- description: ''
  name: Agent 37 Webhooks
  slug: agent-37-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/agent-37/plans/agent-37-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agent-37-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agent-37/rules/agent-37-rules.yml
  title: ''
  type: Spectral
  url: rules/agent-37-rules.yml
- group: design
  href: https://artifacts.apis.io/agent-37/json-ld/agent-37-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agent-37-context.jsonld
- group: design
  href: https://artifacts.apis.io/agent-37/vocabulary/agent-37-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agent-37-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agent-37/asyncapi/agent-37-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agent-37-webhooks.yml
- group: design
  href: https://artifacts.apis.io/agent-37/data-model/agent-37-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agent-37-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.agent37.com/
- group: auth
  href: https://artifacts.apis.io/agent-37/authentication/agent-37-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agent-37-authentication.yml
- group: design
  href: https://artifacts.apis.io/agent-37/conformance/agent-37-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agent-37-conformance.yml
- group: other
  href: https://artifacts.apis.io/agent-37/hosts/agent-37-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agent-37-hosts.yml
- group: other
  href: https://artifacts.apis.io/agent-37/vendors/agent-37-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agent-37-vendors.yml
- group: build
  href: https://artifacts.apis.io/agent-37/packages/agent-37-packages.yml
  title: ''
  type: SDKs
  url: packages/agent-37-packages.yml
- group: build
  href: https://artifacts.apis.io/agent-37/packages/agent-37-packages.yml
  title: ''
  type: Packages
  url: packages/agent-37-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agent37.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agent37.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agent37.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.agent37.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.agent37.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.agent37.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/agent-37/security/agent-37-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/agent-37-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/agent-37/security/agent-37-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agent-37-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agent37.com
created: '2026-12-06'
description: Agent 37 provides a low‑cost cloud sandbox platform for AI agents, enabling developers to run, test, and iterate on autonomous agents with scalable compute resources. The service offers pay‑as‑you‑go pricing, rapid provisioning, and integrations with major AI model providers, targeting startups and enterprises building intelligent assistants, autonomous bots, and multi‑agent workflows. Features include isolated execution environments, secure API keys, monitoring dashboards, and easy deployment via CLI or web UI. Agent 37 aims to lower barriers to entry for AI agent development while maintaining enterprise‑grade security and compliance.
image: https://www.agent37.com/opengraph-image
json_schemas:
- name: DeleteV1WebhooksIdResponse
  property_count: 2
  slug: agent-37-delete-v1-webhooks-id-response
- name: GetV1ResponsesResponse
  property_count: 3
  slug: agent-37-get-v1-responses-response
- name: PostAgent37Request
  property_count: 9
  slug: agent-37-post-agent37-request
- name: PostV1InstancesIdPublicPortsResponse
  property_count: 5
  slug: agent-37-post-v1-instances-id-public-ports-response
- name: PostV1InstancesIdRestartResponse
  property_count: 2
  slug: agent-37-post-v1-instances-id-restart-response
- name: PostV1InstancesIdRestoreResponse
  property_count: 2
  slug: agent-37-post-v1-instances-id-restore-response
jsonld:
- class_count: 19
  name: Agent 37 Context
  property_count: 29
  slug: agent-37-context
layout: provider
modified: '2026-12-06'
name: Agent 37
nav: Providers
network: true
overview: 'Agent 37 is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sandbox, Cloud, Platform, and Automation.


  The Agent 37 catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Agent 37''s developer surface includes authentication, pricing, documentation, engineering blog, getting-started guide, and 17 more developer resources.'
plans:
- name: Agent 37 Plans Pricing
  plan_count: 4
  slug: agent-37-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Agent 37 API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: agent-37-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    base: 38.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.42
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 41.9
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 40.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agent-37/agent-37-2026-12-08T091528.png
security:
- kind: authentication
  name: Agent 37 Authentication
  slug: agent-37-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Agent 37 Domain Security
  slug: agent-37-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Agent 37 Trust Center
  slug: agent-37-trust-center
  summary_line: SOC 2, GDPR
slug: agent-37
tags:
- Artificial Intelligence
- Sandbox
- Cloud
- Platform
- Automation
- Company
website: https://www.agent37.com
---
