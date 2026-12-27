---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Website Screenshot World Agentic Access
  operation_count: 16
  slug: websitescreenshotworld-com-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 2
apis:
- baseURL: https://api.websitescreenshotworld.com
  baseurl_source: declared
  description: On-demand capture of any public URL as an image, PDF, video or page content, synchronously or asynchronously, with retrieval by id, signed render links, account defaults and webhook endpoint managemen
  name: Instant Snap API
  slug: instant-snap-api
- baseURL: https://autoapi.websitescreenshotworld.com
  baseurl_source: declared
  description: Triggers an immediate capture of a page configured in an Auto Schedule, manages webhook endpoints and reads account details, for recurring monitoring and archiving pipelines.
  name: Auto Schedule API
  slug: auto-schedule-api
- description: Remote Streamable HTTP MCP server exposing Instant Snap captures and page reading as tools for AI assistants, authenticated with an Instant Snap key or by signing in.
  name: Website Screenshot World MCP Server
  slug: mcp-server
artifact_total: 24
asyncapis:
- description: ''
  name: Websitescreenshotworld Com Webhooks
  slug: websitescreenshotworld-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/websitescreenshotworld-com/agentic-access/websitescreenshotworld-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/websitescreenshotworld-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/websitescreenshotworld-com/rate-limits/websitescreenshotworld-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/websitescreenshotworld-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/websitescreenshotworld-com/plans/websitescreenshotworld-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/websitescreenshotworld-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/websitescreenshotworld-com/rules/websitescreenshotworld-com-rules.yml
  title: ''
  type: Spectral
  url: rules/websitescreenshotworld-com-rules.yml
- group: design
  href: https://artifacts.apis.io/websitescreenshotworld-com/json-ld/websitescreenshotworld-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/websitescreenshotworld-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/websitescreenshotworld-com/vocabulary/websitescreenshotworld-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/websitescreenshotworld-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/websitescreenshotworld-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/websitescreenshotworld-com/asyncapi/websitescreenshotworld-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/websitescreenshotworld-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/websitescreenshotworld-com/data-model/websitescreenshotworld-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/websitescreenshotworld-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/websitescreenshotworld-com/conventions/websitescreenshotworld-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/websitescreenshotworld-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/websitescreenshotworld-com/conventions/websitescreenshotworld-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/websitescreenshotworld-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/websitescreenshotworld-com/security/websitescreenshotworld-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/websitescreenshotworld-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/websitescreenshotworld-com/lifecycle/websitescreenshotworld-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/websitescreenshotworld-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/websitescreenshotworld-com/errors/websitescreenshotworld-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/websitescreenshotworld-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/websitescreenshotworld-com/conformance/websitescreenshotworld-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/websitescreenshotworld-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/websitescreenshotworld-com/llms/websitescreenshotworld-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/websitescreenshotworld-com-llms.txt
- group: build
  href: https://artifacts.apis.io/websitescreenshotworld-com/mcp/websitescreenshotworld-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/websitescreenshotworld-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/websitescreenshotworld-com/mcp/websitescreenshotworld-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/websitescreenshotworld-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/websitescreenshotworld-com/well-known/websitescreenshotworld-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/websitescreenshotworld-com-security.txt
- group: agent
  href: https://artifacts.apis.io/websitescreenshotworld-com/well-known/websitescreenshotworld-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/websitescreenshotworld-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/websitescreenshotworld-com/hosts/websitescreenshotworld-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/websitescreenshotworld-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/websitescreenshotworld-com/integrations/websitescreenshotworld-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/websitescreenshotworld-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/websitescreenshotworld-com/packages/websitescreenshotworld-com-packages.yml
  title: ''
  type: Packages
  url: packages/websitescreenshotworld-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.websitescreenshotworld.com/integrations/webhooks
- group: operate
  title: ''
  type: StatusPage
  url: https://status.websitescreenshotworld.com
- group: build
  title: ''
  type: SDKs
  url: https://www.websitescreenshotworld.com/api-documentation/client-libraries
- group: auth
  href: https://artifacts.apis.io/websitescreenshotworld-com/authentication/websitescreenshotworld-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/websitescreenshotworld-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/websitescreenshotworld-com/security/websitescreenshotworld-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/websitescreenshotworld-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/websitescreenshotworld-com/security/websitescreenshotworld-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/websitescreenshotworld-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.websitescreenshotworld.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.websitescreenshotworld.com/documentation/api-screenshots
- group: docs
  title: ''
  type: APIReference
  url: https://www.websitescreenshotworld.com/api-documentation
- group: company
  title: ''
  type: Blog
  url: https://www.websitescreenshotworld.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.websitescreenshotworld.com/documentation/quick-start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/websitescreenshotworld
- group: commercial
  title: ''
  type: Pricing
  url: https://www.websitescreenshotworld.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.websitescreenshotworld.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.websitescreenshotworld.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.websitescreenshotworld.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.websitescreenshotworld.com/contact
- group: build
  title: ''
  type: Integrations
  url: https://www.websitescreenshotworld.com/integrations
created: '2026-12-11'
description: Website Screenshot World is a subscription service that captures public web pages as full-page or viewport screenshots, PDFs, scroll videos and page text, on a schedule or on demand. It offers the Instant Snap API for on-demand captures, the Auto Schedule API for triggering recurring captures, signed webhooks, a remote MCP server for AI assistants, and official client libraries in seven languages.
image: https://www.websitescreenshotworld.com/favicon.ico
json_schemas:
- name: Account
  property_count: 5
  slug: websitescreenshotworld-com-account
- name: CaptureRequest
  property_count: 30
  slug: websitescreenshotworld-com-capture-request
- name: Capture
  property_count: 25
  slug: websitescreenshotworld-com-capture
- name: Defaults
  property_count: 26
  slug: websitescreenshotworld-com-defaults
- name: TriggerResult
  property_count: 6
  slug: websitescreenshotworld-com-trigger-result
- name: WebhookEndpointCreate
  property_count: 5
  slug: websitescreenshotworld-com-webhook-endpoint-create
- name: WebhookEndpointCreated
  property_count: 14
  slug: websitescreenshotworld-com-webhook-endpoint-created
- name: WebhookEndpointDeleted
  property_count: 3
  slug: websitescreenshotworld-com-webhook-endpoint-deleted
- name: WebhookEndpoint
  property_count: 13
  slug: websitescreenshotworld-com-webhook-endpoint
jsonld:
- class_count: 14
  name: Websitescreenshotworld Com Context
  property_count: 78
  slug: websitescreenshotworld-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.websitescreenshotworld.com over streamable HTTP requiring an API key; 5 tools listed.
  name: Website Screenshot World MCP Server
  slug: website-screenshot-world-mcp-server
modified: '2026-12-11'
name: Website Screenshot World
nav: Providers
network: true
overview: 'Website Screenshot World publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Instant Snap API, Auto Schedule API, and 1 more. Tagged areas include Screenshots, Web Capture, PDF, Website Monitoring, and Archiving.


  The Website Screenshot World catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Website Screenshot World''s developer surface includes authentication, documentation, API reference, engineering blog, getting-started guide, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Website Screenshot World Plans Pricing
  plan_count: 3
  slug: websitescreenshotworld-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Website Screenshot World Rate Limits
  slug: websitescreenshotworld-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Website Screenshot World API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 8
  slug: websitescreenshotworld-com-rules
score:
  band: strong
  composite: 65.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.81
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 84.4
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Website Screenshot World Authentication
  slug: websitescreenshotworld-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Website Screenshot World Domain Security
  slug: websitescreenshotworld-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Website Screenshot World Vulnerability Disclosure
  slug: websitescreenshotworld-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: capture-a-page
  slug: websitescreenshotworld-com-capture-a-page
  url: https://artifacts.apis.io/websitescreenshotworld-com/skills/websitescreenshotworld-com-capture-a-page.md
- name: subscribe-to-capture-events
  slug: websitescreenshotworld-com-subscribe-to-capture-events
  url: https://artifacts.apis.io/websitescreenshotworld-com/skills/websitescreenshotworld-com-subscribe-to-capture-events.md
slug: websitescreenshotworld-com
tags:
- Screenshots
- Web Capture
- PDF
- Website Monitoring
- Archiving
- Change Detection
- MCP
website: https://www.websitescreenshotworld.com
---
