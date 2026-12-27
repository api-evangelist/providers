---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 21.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides a stateless Model Context Protocol over streamable HTTP with tools for creating, listing, and managing webhook buckets. No authentication required.
  name: MCP Server
  slug: mcp-server
- description: WebhookTest API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: WebhookTest API
  slug: webhooktest-net-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/webhooktest-net/rules/webhooktest-net-rules.yml
  title: ''
  type: Spectral
  url: rules/webhooktest-net-rules.yml
- group: design
  href: https://artifacts.apis.io/webhooktest-net/json-ld/webhooktest-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webhooktest-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/webhooktest-net/vocabulary/webhooktest-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webhooktest-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/webhooktest-net/data-model/webhooktest-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/webhooktest-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/webhooktest-net/conformance/webhooktest-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webhooktest-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/webhooktest-net/llms/webhooktest-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webhooktest-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/webhooktest-net/mcp/webhooktest-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/webhooktest-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/webhooktest-net/well-known/webhooktest-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webhooktest-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/webhooktest-net/hosts/webhooktest-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webhooktest-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/webhooktest-net/vendors/webhooktest-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webhooktest-net-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://webhooktest.net/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webhooktest.net/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://webhooktest.net/guides/mcp-webhook-inspector
- group: company
  title: ''
  type: Blog
  url: https://webhooktest.net/blog
- group: auth
  href: https://artifacts.apis.io/webhooktest-net/security/webhooktest-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webhooktest-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webhooktest.net/
created: '2026-11-28'
description: WebhookTest.net provides a free online webhook and callback testing service that lets developers create temporary public endpoints, inspect live HTTP requests, and configure custom responses without any sign‑up. It supports real‑time debugging of integrations, offers a simple UI for viewing headers, payloads, and source IPs, and includes features like custom status codes, response bodies, and retention policies for test data. Ideal for development and QA, the platform ensures safe testing by advising against sending production secrets to the public endpoints.
image: https://webhooktest.net/social-preview.png
json_schemas:
- name: PostPaymentSucceededRequest
  property_count: 3
  slug: webhooktest-net-post-payment-succeeded-request
- name: PostSyntheticDemoCompareMainRequest
  property_count: 13
  slug: webhooktest-net-post-synthetic-demo-compare-main-request
- name: PostWebhookBucketidRequest
  property_count: 13
  slug: webhooktest-net-post-webhook-bucketid-request
jsonld:
- class_count: 3
  name: Webhooktest Net Context
  property_count: 16
  slug: webhooktest-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at webhooktest.net.
  name: WebhookTest MCP Server
  slug: webhooktest-net-mcp-yml
modified: '2026-11-28'
name: WebhookTest
nav: Providers
network: true
overview: 'WebhookTest is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Webhook, Testing, Developer Tools, and No Sign Up.


  The WebhookTest catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WebhookTest''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: WebhookTest API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: webhooktest-net-rules
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 19.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.25
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 21.5
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WebhookTest Domain Security
  slug: webhooktest-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: webhooktest-net
tags:
- Webhook
- Testing
- Developer Tools
- No Sign Up
website: https://webhooktest.net/
---
