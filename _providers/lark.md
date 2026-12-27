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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Lark provides a testing platform with APIs for managing synthetic monitoring, alerts, and reports.
  name: Lark API
  slug: lark-api-2
- baseURL: https://api.getlark.ai
  baseurl_source: declared
  description: Lark API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: Lark API
  slug: lark-api
artifact_total: 8
asyncapis:
- description: ''
  name: Lark Webhooks
  slug: lark-webhooks
common:
- group: other
  href: https://artifacts.apis.io/lark/vendors/lark-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lark-vendors.yml
- group: design
  href: https://artifacts.apis.io/lark/rules/lark-rules.yml
  title: ''
  type: Spectral
  url: rules/lark-rules.yml
- group: design
  href: https://artifacts.apis.io/lark/json-ld/lark-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lark-context.jsonld
- group: design
  href: https://artifacts.apis.io/lark/vocabulary/lark-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lark-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lark/asyncapi/lark-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lark-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lark/data-model/lark-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lark-data-model.yml
- group: build
  href: https://artifacts.apis.io/lark/cli/lark-cli.yml
  title: ''
  type: CLI
  url: cli/lark-cli.yml
- group: auth
  href: https://artifacts.apis.io/lark/authentication/lark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lark-authentication.yml
- group: design
  href: https://artifacts.apis.io/lark/conformance/lark-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lark-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lark/llms/lark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lark-llms.txt
- group: other
  href: https://artifacts.apis.io/lark/a2a/lark-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lark-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lark/well-known/lark-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lark-well-known.yml
- group: other
  href: https://artifacts.apis.io/lark/hosts/lark-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lark-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getlark.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getlark.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getlark
- group: company
  title: ''
  type: Blog
  url: https://getlark.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getlark.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getlark.ai/
- group: auth
  href: https://artifacts.apis.io/lark/security/lark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getlark.ai/
coverage:
  checked: '2026-12-20'
  detail: Documentation is available but no OpenAPI, GraphQL, AsyncAPI, or gRPC spec could be found.
  evidence:
  - status: 404
    url: https://docs.getlark.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Lark provides always‑on, self‑healing, end‑to‑end testing for every surface of your product. Built by ex‑Stripe engineers, it continuously monitors APIs, web UIs and mobile apps, detecting regressions and outages in real time. The platform offers synthetic monitoring, alerting, and detailed reporting to help teams maintain reliability and performance across all digital touchpoints.
image: https://framerusercontent.com/images/5lWb8xdrnUMuZg4ZzEMN4j3WyMQ.png
json_schemas:
- name: PutWorkflowsWfAbc123Request
  property_count: 1
  slug: lark-put-workflows-wf-abc123-request
jsonld:
- class_count: 1
  name: Lark Context
  property_count: 1
  slug: lark-context
layout: provider
modified: '2026-12-20'
name: Lark
nav: Providers
network: true
overview: 'Lark is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Testing, Monitoring, Synthetic, and Reliability.


  The Lark catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Lark''s developer surface includes CLI, authentication, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Lark API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: lark-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 29.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.22
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.3
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 11.9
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Lark Authentication
  slug: lark-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lark Domain Security
  slug: lark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lark
tags:
- Company
- Testing
- Monitoring
- Synthetic
- Reliability
website: https://getlark.ai/
---
