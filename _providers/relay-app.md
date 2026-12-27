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
  band: agent-ready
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Relay App Agentic Access
  operation_count: 8
  slug: relay-app-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.relay.app
  baseurl_source: declared
  description: Operations for managing and inspecting workflow run instances
  name: Relay App Runs API
  slug: relay-app-runs-api
- baseURL: https://api.relay.app
  baseurl_source: declared
  description: Webhook trigger endpoints for initiating workflow runs
  name: Relay App Webhooks API
  slug: relay-app-webhooks-api
- baseURL: https://api.relay.app
  baseurl_source: declared
  description: Operations for managing and triggering workflow runs
  name: Relay App Workflows API
  slug: relay-app-workflows-api
artifact_total: 22
collections:
- collection_type: open
  name: Relay App Automation Runs API
  slug: open-relay-app-runs-api
- collection_type: open
  name: Relay App Automation Runs Webhooks API
  slug: open-relay-app-webhooks-api
- collection_type: open
  name: Relay App Automation Runs Workflows API
  slug: open-relay-app-workflows-api
- collection_type: open
  name: Relay App Automation API
  slug: open-relay-app
common:
- group: commercial
  href: https://artifacts.apis.io/relay-app/plans/relay-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/relay-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/relay-app/rate-limits/relay-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/relay-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/relay-app/finops/relay-app-finops.yml
  title: ''
  type: FinOps
  url: finops/relay-app-finops.yml
- group: agent
  href: https://artifacts.apis.io/relay-app/agentic-access/relay-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/relay-app-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/relay-app/security/relay-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relay-app-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/relay-app/authentication/relay-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/relay-app-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tryrelayapp
- group: company
  title: ''
  type: Website
  url: https://www.relay.app
- group: docs
  title: ''
  type: Documentation
  url: https://docs.relay.app/
- group: build
  title: ''
  type: Integrations
  url: https://www.relay.app/apps
- group: company
  title: ''
  type: Blog
  url: https://www.relay.app/blog
- group: other
  title: ''
  type: Features
  url: https://www.relay.app/features
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/relay-app/refs/heads/main/json-ld/relay-app-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/relay-app/refs/heads/main/vocabulary/relay-app-vocabulary.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/relay-app/refs/heads/main/rules/relay-app-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.relay.app/llms.txt
created: '2026-03-16'
description: Relay.app is an AI-powered workflow automation platform that converts plain language into reliable visual workflows across 200+ app integrations. It supports webhook triggers, custom HTTP requests, scheduled automation, human-in-the-loop approval workflows, and MCP server tooling for AI agent integration. Developer features include API-triggered workflows, custom JavaScript execution, and integration with OpenAI, Anthropic, and other AI providers.
examples:
- key_count: 4
  name: Relay App Approve Workflow Step Example
  slug: relay-app-approve-workflow-step-example
- key_count: 4
  name: Relay App Trigger Webhook Example
  slug: relay-app-trigger-webhook-example
finops:
- has_sources: false
  method: generated
  name: Relay App Finops
  primary_unit: request
  service_category: API
  slug: relay-app-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/relay-app.png
json_schemas:
- name: Relay App Workflow Run
  property_count: 7
  slug: relay-app-workflow-run
- name: Relay App Workflow
  property_count: 7
  slug: relay-app-workflow
json_structures:
- name: Relay App Workflow Structure
  property_count: 0
  slug: relay-app-workflow-structure
jsonld:
- class_count: 0
  name: Relay App Context
  property_count: 22
  slug: relay-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.relay.app over HTTP.
  name: Relay App MCP Server
  slug: relay-app
modified: '2026-05-19'
name: Relay App
nav: Providers
network: true
overview: 'Relay App publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Runs API, Webhooks API, and Workflows API. Tagged areas include Automation, Workflows, Integration, No-Code, and Artificial Intelligence.


  The Relay App catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Relay App''s developer surface includes authentication, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Relay App Plans Pricing
  plan_count: 3
  slug: relay-app-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Relay App Rate Limits
  slug: relay-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Relay App — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: relay-app-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Relay App API Rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 7
  slug: relay-app-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.25
  coverage:
    artifact_dirs: 21
    catalog_earned: 64.5
    catalog_earned_first_party: 0.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 67.3
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 29.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/relay-app/relay-app-2026-06-20T192825.png
security:
- kind: authentication
  name: Relay App Authentication
  slug: relay-app-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Relay App Domain Security
  slug: relay-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: relay-app
tags:
- Automation
- Workflows
- Integration
- No-Code
- Artificial Intelligence
- Webhook
- Workflow Automation
website: https://www.relay.app
---
