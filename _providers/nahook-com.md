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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 17.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Send webhook payloads to Nahook over HTTP. Provides authentication details, base URL, and SDK setup.
  name: Nahook Ingestion API
  slug: nahook-ingestion-api
- baseURL: https://api.nahook.com
  baseurl_source: declared
  description: 'Nahook API as documented publicly: 26 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Nahook API
  slug: nahook-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/nahook-com/capabilities/nahook-com-capability-edges.yml
  title: Nahook Business Capability Map
  type: CapabilityMap
  url: capabilities/nahook-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/nahook-com/rules/nahook-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nahook-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nahook-com/json-ld/nahook-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nahook-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nahook-com/vocabulary/nahook-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nahook-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nahook-com/data-model/nahook-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nahook-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/nahook-com/cli/nahook-com-cli.yml
  title: ''
  type: CLI
  url: cli/nahook-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/nahook-com/authentication/nahook-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nahook-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/nahook-com/conformance/nahook-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nahook-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nahook-com/llms/nahook-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nahook-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nahook-com/hosts/nahook-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nahook-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nahook-com/vendors/nahook-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nahook-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nahook.com/terms
- group: build
  title: ''
  type: SDKs
  url: https://nahook.com/sdks
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nahook.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getnahook
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nahook.com/quickstart
- group: auth
  href: https://artifacts.apis.io/nahook-com/security/nahook-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nahook-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nahook.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nahook.com
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.nahook.com#pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.nahook.com
coverage:
  checked: '2026-11-19'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.nahook.com/ingestion-api/overview/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Nahook provides reliable webhook infrastructure, allowing developers to send events, route them to subscribers, and automatically retry on failure. Their platform offers production‑grade delivery with eight SDKs, a CLI, and an MCP server for AI agents. The service is hosted at https://nahook.com and includes a dashboard for managing event types and subscriptions, detailed documentation, pricing plans, and open‑source SDKs.
image: https://nahook.com/og-default.png
json_schemas:
- name: GetManagementV1WorkspacesStringApplicationsResponse
  property_count: 8
  slug: nahook-com-get-management-v1-workspaces-string-applications-response
- name: GetManagementV1WorkspacesStringAuditLogsResponse
  property_count: 4
  slug: nahook-com-get-management-v1-workspaces-string-audit-logs-response
- name: GetManagementV1WorkspacesStringDeliveriesStringResponse
  property_count: 12
  slug: nahook-com-get-management-v1-workspaces-string-deliveries-string-response
- name: GetManagementV1WorkspacesStringEndpointsResponse
  property_count: 12
  slug: nahook-com-get-management-v1-workspaces-string-endpoints-response
- name: PatchManagementV1WorkspacesWorkspaceidEndpointsStringRespons
  property_count: 12
  slug: nahook-com-patch-management-v1-workspaces-workspaceid-endpoints-string-respons
- name: PostManagementV1WorkspacesStringEndpointsResponse
  property_count: 12
  slug: nahook-com-post-management-v1-workspaces-string-endpoints-response
jsonld:
- class_count: 24
  name: Nahook Com Context
  property_count: 38
  slug: nahook-com-context
layout: provider
modified: '2026-11-19'
name: Nahook
nav: Providers
network: true
overview: 'Nahook is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Webhook, Software-as-a-Service, Developer Tools, and Automation.


  The Nahook catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nahook''s developer surface includes CLI, authentication, getting-started guide, documentation, pricing, and 16 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Nahook API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: nahook-com-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 30.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.89
  coverage:
    artifact_dirs: 21
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 48.8
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.9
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nahook Authentication
  slug: nahook-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Nahook Domain Security
  slug: nahook-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nahook-com
tags:
- Webhook
- Software-as-a-Service
- Developer Tools
- Automation
website: https://nahook.com/
---
