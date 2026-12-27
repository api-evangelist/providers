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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Statuser public REST API for monitoring services
  name: Statuser API
  slug: statuser-api
- baseURL: https://api.statuser.cloud
  baseurl_source: declared
  description: Statuser API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider's own document.
  name: Statuser API
  slug: statuser-cloud-api
artifact_total: 15
asyncapis:
- description: ''
  name: Statuser Cloud Webhooks
  slug: statuser-cloud-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/statuser-cloud/plans/statuser-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/statuser-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/statuser-cloud/rules/statuser-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/statuser-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/statuser-cloud/json-ld/statuser-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/statuser-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/statuser-cloud/vocabulary/statuser-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/statuser-cloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/statuser-cloud/asyncapi/statuser-cloud-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/statuser-cloud-webhooks.yml
- group: design
  href: https://artifacts.apis.io/statuser-cloud/data-model/statuser-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/statuser-cloud-data-model.yml
- group: build
  href: https://artifacts.apis.io/statuser-cloud/cli/statuser-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/statuser-cloud-cli.yml
- group: operate
  href: https://artifacts.apis.io/statuser-cloud/changelog/statuser-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/statuser-cloud-changelog.yml
- group: auth
  href: https://artifacts.apis.io/statuser-cloud/authentication/statuser-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/statuser-cloud-authentication.yml
- group: design
  href: https://artifacts.apis.io/statuser-cloud/conformance/statuser-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/statuser-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/statuser-cloud/llms/statuser-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/statuser-cloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/statuser-cloud/mcp/statuser-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/statuser-cloud-mcp.yml
- group: other
  href: https://artifacts.apis.io/statuser-cloud/hosts/statuser-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/statuser-cloud-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://statuser.cloud/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://statuser.cloud/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://statuser.cloud/docs/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.statuser.cloud`
- group: auth
  href: https://artifacts.apis.io/statuser-cloud/security/statuser-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statuser-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://statuser.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://statuser.cloud/docs
- group: docs
  title: ''
  type: APIReference
  url: https://statuser.cloud/api-reference.md
- group: commercial
  title: ''
  type: Pricing
  url: https://statuser.cloud/pricing
- group: company
  title: ''
  type: Blog
  url: https://statuser.cloud/blog
- group: operate
  title: ''
  type: Support
  url: https://statuser.cloud/contacts
- group: operate
  title: ''
  type: StatusPage
  url: https://uptime.statuser.cloud
created: '2026-11-25'
description: Statuser provides a comprehensive website and server monitoring service with real‑time alerts, uptime checks, SSL certificate monitoring, DNS and port verification, and AI‑driven incident analysis. Users can track site availability, performance metrics, and receive notifications via email, SMS, or integrations such as Slack and Discord. The platform also offers detailed reporting, historical incident logs, and customizable monitoring scenarios for businesses of all sizes.
image: https://statuser.cloud/images/opengraph-image.jpg?v=4
json_schemas:
- name: PatchV1AccountResponse
  property_count: 2
  slug: statuser-cloud-patch-v1-account-response
- name: PatchV1ServersIdRequest
  property_count: 5
  slug: statuser-cloud-patch-v1-servers-id-request
- name: PostV1HolidayModeRequest
  property_count: 1
  slug: statuser-cloud-post-v1-holiday-mode-request
- name: PostV1ServersIdScenarioRunResponse
  property_count: 6
  slug: statuser-cloud-post-v1-servers-id-scenario-run-response
- name: PostV1ServersRequest
  property_count: 4
  slug: statuser-cloud-post-v1-servers-request
- name: PostV1TelegramLinkedIdTestNotifyResponse
  property_count: 3
  slug: statuser-cloud-post-v1-telegram-linked-id-test-notify-response
jsonld:
- class_count: 51
  name: Statuser Cloud Context
  property_count: 15
  slug: statuser-cloud-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.statuser.cloud requiring an API key.
  name: Statuser MCP Server
  slug: statuser-cloud-mcp-yml
modified: '2026-11-25'
name: Statuser
nav: Providers
network: true
overview: 'Statuser is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Monitoring, Uptime, Alerts, and Software-as-a-Service.


  The Statuser catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Statuser''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, API reference, pricing, and 18 more developer resources.'
plans:
- name: Statuser Plans Pricing
  plan_count: 2
  slug: statuser-cloud-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Statuser API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: statuser-cloud-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 44.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.55
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 36.8
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.5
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
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Statuser Authentication
  slug: statuser-cloud-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Statuser Domain Security
  slug: statuser-cloud-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: statuser-cloud
tags:
- Company
- Monitoring
- Uptime
- Alerts
- Software-as-a-Service
website: https://statuser.cloud/
---
