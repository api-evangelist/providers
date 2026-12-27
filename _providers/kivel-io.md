---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 125
  human_in_the_loop: 12
  name: Kivel Agentic Access
  operation_count: 232
  slug: kivel-io-agentic-access
  summary_line: 232 operations · 125 acting · 12 human-in-the-loop
api_count: 1
apis:
- baseURL: https://kivel.io
  baseurl_source: declared
  description: Workspace accounts, role-limited keys, and usage. Browser session mutations require Origin matching the configured site.
  name: Kivel Accounts API
  slug: kivel-io-accounts-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: The Agent email API from Kivel, for agent email.
  name: Kivel Agent email API
  slug: kivel-io-agent-email-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: The Agent memory API from Kivel, for agent memory.
  name: Kivel Agent memory API
  slug: kivel-io-agent-memory-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: The Agents API from Kivel, for agents.
  name: Kivel Agents API
  slug: kivel-io-agents-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: The Authenticators API from Kivel, for authenticators.
  name: Kivel Authenticators API
  slug: kivel-io-authenticators-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: Dodo Payments subscriptions. Checkout remains disabled until configured.
  name: Kivel Billing API
  slug: kivel-io-billing-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: The Email inboxes API from Kivel, for email inboxes.
  name: Kivel Email inboxes API
  slug: kivel-io-email-inboxes-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: Share files with public or private access.
  name: Kivel Files API
  slug: kivel-io-files-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: The Human approvals API from Kivel, for human approvals.
  name: Kivel Human approvals API
  slug: kivel-io-human-approvals-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: Inspect ownership, retention, and resource expiry.
  name: Kivel Lifecycle API
  slug: kivel-io-lifecycle-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: Connect agents through Streamable HTTP at /mcp. Discover available operations with tools/list.
  name: Kivel MCP API
  slug: kivel-io-mcp-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: Manage mock API configurations.
  name: Kivel Mock APIs API
  slug: kivel-io-mock-apis-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: Call your configured routes.
  name: Kivel Mock endpoints API
  slug: kivel-io-mock-endpoints-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: Configurable static tools for agent integration testing.
  name: Kivel Mock MCP servers API
  slug: kivel-io-mock-mcp-servers-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: The Monitors API from Kivel, for monitors.
  name: Kivel Monitors API
  slug: kivel-io-monitors-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: Original CC0 instrumental tracks and byte-range audio playback.
  name: Kivel Music library API
  slug: kivel-io-music-library-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: Test OAuth and OpenID Connect with synthetic users and controlled failures.
  name: Kivel OAuth test providers API
  slug: kivel-io-oauth-test-providers-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: The Phone numbers API from Kivel, for phone numbers.
  name: Kivel Phone numbers API
  slug: kivel-io-phone-numbers-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: Service health.
  name: Kivel Platform API
  slug: kivel-io-platform-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: The Scheduled jobs API from Kivel, for scheduled jobs.
  name: Kivel Scheduled jobs API
  slug: kivel-io-scheduled-jobs-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: The SMTP capture API from Kivel, for smtp capture.
  name: Kivel SMTP capture API
  slug: kivel-io-smtp-capture-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: The Status pages API from Kivel, for status pages.
  name: Kivel Status pages API
  slug: kivel-io-status-pages-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: The Test payments API from Kivel, for test payments.
  name: Kivel Test payments API
  slug: kivel-io-test-payments-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: Hosted versions of local formatters, encoders, and generators.
  name: Kivel Utilities API
  slug: kivel-io-utilities-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: The Vault API from Kivel, for vault.
  name: Kivel Vault API
  slug: kivel-io-vault-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: Capture and inspect callbacks.
  name: Kivel Webhook inboxes API
  slug: kivel-io-webhook-inboxes-api
- baseURL: https://kivel.io
  baseurl_source: declared
  description: The Workspace API from Kivel, for workspace.
  name: Kivel Workspace API
  slug: kivel-io-workspace-api
artifact_total: 43
common:
- group: agent
  href: https://artifacts.apis.io/kivel-io/agentic-access/kivel-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kivel-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/kivel-io/rate-limits/kivel-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kivel-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kivel-io/plans/kivel-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kivel-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kivel-io/rules/kivel-io-rules.yml
  title: ''
  type: Spectral
  url: rules/kivel-io-rules.yml
- group: design
  href: https://artifacts.apis.io/kivel-io/json-ld/kivel-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kivel-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/kivel-io/vocabulary/kivel-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kivel-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kivel-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kivel-io/data-model/kivel-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kivel-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/kivel-io/conventions/kivel-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kivel-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/kivel-io/conventions/kivel-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kivel-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kivel-io/authentication/kivel-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kivel-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/kivel-io/errors/kivel-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kivel-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kivel-io/conformance/kivel-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kivel-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kivel-io/llms/kivel-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kivel-io-llms.txt
- group: other
  href: https://artifacts.apis.io/kivel-io/hosts/kivel-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kivel-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kivel-io/vendors/kivel-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kivel-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/kivel-io/packages/kivel-io-packages.yml
  title: ''
  type: SDKs
  url: packages/kivel-io-packages.yml
- group: build
  href: https://artifacts.apis.io/kivel-io/packages/kivel-io-packages.yml
  title: ''
  type: Packages
  url: packages/kivel-io-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://kivel.io/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kivel.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kivel.io/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://kivel.io/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://kivel.io/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kivel.io/catalog/developer/
- group: company
  title: ''
  type: Blog
  url: https://kivel.io/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://kivel.io/docs/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://kivel.io/docs/reference/
- group: auth
  href: https://artifacts.apis.io/kivel-io/security/kivel-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kivel-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kivel.io/
created: '2026-12-25'
description: Kivel provides email inboxes, webhook URLs, and mock APIs tailored for AI agents such as Claude, Code, Cursor, and Codex. It offers a Managed Communication Platform (MCP) that developers can use in development, CI, and production environments to simulate email interactions and webhook events without external dependencies.
image: https://kivel.io/opengraph-image
json_schemas:
- name: CapturedRequest
  property_count: 13
  slug: kivel-io-captured-request
- name: InboxCredentials
  property_count: 7
  slug: kivel-io-inbox-credentials
- name: MockConfig
  property_count: 7
  slug: kivel-io-mock-config
- name: MockInfo
  property_count: 14
  slug: kivel-io-mock-info
- name: MockMcpConfig
  property_count: 4
  slug: kivel-io-mock-mcp-config
- name: ResourceCredentials
  property_count: 8
  slug: kivel-io-resource-credentials
jsonld:
- class_count: 13
  name: Kivel Io Context
  property_count: 64
  slug: kivel-io-context
layout: provider
modified: '2026-12-25'
name: Kivel
nav: Providers
network: true
overview: 'Kivel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Accounts API, Agent email API, Agent memory API, and 24 more. Tagged areas include Company, Artificial Intelligence, Email, Webhook, and Mock API.


  The Kivel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kivel''s developer surface includes authentication, pricing, documentation, engineering blog, getting-started guide, API reference, and 23 more developer resources.'
plans:
- name: Kivel Plans Pricing
  plan_count: 3
  slug: kivel-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Kivel Rate Limits
  slug: kivel-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Kivel API Rules
  rule_count: 55
  severity_counts:
    error: 34
    hint: 0
    info: 5
    warn: 16
  slug: kivel-io-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.67
  coverage:
    artifact_dirs: 24
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 64.3
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Kivel Authentication
  slug: kivel-io-authentication
  summary_line: 9 schemes
- kind: domain-security
  name: Kivel Domain Security
  slug: kivel-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: kivel-io-manage-workspace-members
  slug: kivel-io-manage-workspace-members
  url: https://artifacts.apis.io/kivel-io/skills/kivel-io-manage-workspace-members.md
- name: kivel-io-send-mcp-message
  slug: kivel-io-send-mcp-message
  url: https://artifacts.apis.io/kivel-io/skills/kivel-io-send-mcp-message.md
- name: kivel-io-webhook-inbox-capture
  slug: kivel-io-webhook-inbox-capture
  url: https://artifacts.apis.io/kivel-io/skills/kivel-io-webhook-inbox-capture.md
slug: kivel-io
tags:
- Company
- Artificial Intelligence
- Email
- Webhook
- Mock API
website: https://kivel.io/
---
