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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.openinbox.io/api
  baseurl_source: declared
  description: 'REST API for programmatic disposable inboxes: create, list, inspect and delete inboxes, list and read emails (with a clean textBody and extracted verification codes and links), long-poll an inbox unti'
  name: OpenInbox API
  slug: openinbox-api
artifact_total: 12
asyncapis:
- description: ''
  name: Openinbox Io Webhooks
  slug: openinbox-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/openinbox-io/rate-limits/openinbox-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openinbox-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openinbox-io/plans/openinbox-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openinbox-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openinbox-io/rules/openinbox-io-rules.yml
  title: ''
  type: Spectral
  url: rules/openinbox-io-rules.yml
- group: design
  href: https://artifacts.apis.io/openinbox-io/json-ld/openinbox-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openinbox-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/openinbox-io/vocabulary/openinbox-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openinbox-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openinbox-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openinbox-io/asyncapi/openinbox-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/openinbox-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/openinbox-io/data-model/openinbox-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openinbox-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/openinbox-io/changelog/openinbox-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openinbox-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/openinbox-io/conventions/openinbox-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openinbox-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/openinbox-io/authentication/openinbox-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openinbox-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/openinbox-io/lifecycle/openinbox-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openinbox-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openinbox-io/errors/openinbox-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openinbox-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openinbox-io/conformance/openinbox-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openinbox-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/openinbox-io/mcp/openinbox-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/openinbox-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/openinbox-io/mcp/openinbox-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openinbox-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/openinbox-io/hosts/openinbox-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openinbox-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/openinbox-io/integrations/openinbox-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/openinbox-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openinbox-io/vendors/openinbox-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openinbox-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/openinbox-io/packages/openinbox-io-packages.yml
  title: ''
  type: SDKs
  url: packages/openinbox-io-packages.yml
- group: build
  href: https://artifacts.apis.io/openinbox-io/packages/openinbox-io-packages.yml
  title: ''
  type: Packages
  url: packages/openinbox-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://openinbox.io/
- group: auth
  href: https://artifacts.apis.io/openinbox-io/security/openinbox-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openinbox-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openinbox.io/for-developers
- group: docs
  title: ''
  type: Documentation
  url: https://openinbox.io/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://openinbox.io/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://openinbox.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://openinbox.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://openinbox.io/changelog
- group: operate
  title: ''
  type: Support
  url: https://openinbox.io/help
- group: operate
  title: ''
  type: Contact
  url: https://openinbox.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openinbox.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openinbox.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openinbox-io
- group: build
  title: openinbox-mcp (MCP server)
  type: SourceCode
  url: https://github.com/openinbox-io/openinbox-mcp
- group: build
  title: n8n-nodes-openinbox
  type: SourceCode
  url: https://github.com/openinbox-io/n8n-nodes-openinbox
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/openinbox
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://openinbox.io/delete-account
created: '2026-12-25'
description: OpenInbox (openinbox.io, operated by DevNPlay) is a temporary / disposable email service with a developer REST API for creating inboxes, reading incoming emails, long-polling for verification messages with extracted one-time codes and links, and receiving webhook notifications. It targets CI/CD and QA email-flow testing and AI agents, which it serves through an open-source local MCP server (openinbox-mcp) and an n8n community node. API access is included in paid Pro, Business, Premium and 7-Day Pass plans.
image: https://openinbox.io/og-image.png
json_schemas:
- name: PostV1InboxesResponse
  property_count: 6
  slug: openinbox-io-post-v1-inboxes-response
jsonld:
- class_count: 6
  name: Openinbox Io Context
  property_count: 14
  slug: openinbox-io-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 8 tools listed.
  name: OpenInbox MCP server
  slug: io-github-openinbox-io-openinbox-mcp
modified: '2026-12-25'
name: OpenInbox
nav: Providers
network: true
overview: 'OpenInbox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Temporary Email, Disposable Email, and Email Testing.


  The OpenInbox catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  OpenInbox''s developer surface includes changelog, authentication, documentation, API reference, pricing, engineering blog, support, and 31 more developer resources.'
plans:
- name: OpenInbox Plans Pricing
  plan_count: 5
  slug: openinbox-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: OpenInbox Rate Limits
  slug: openinbox-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: OpenInbox API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: openinbox-io-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 47.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.63
  coverage:
    artifact_dirs: 26
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 31.3
    developer_ergonomics: 64.5
    discoverability: 65.0
    operational_transparency: 54.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpenInbox Authentication
  slug: openinbox-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OpenInbox Domain Security
  slug: openinbox-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: openinbox-io-email-webhooks
  slug: openinbox-io-email-webhooks
  url: https://artifacts.apis.io/openinbox-io/skills/openinbox-io-email-webhooks.md
- name: openinbox-io-receive-verification-code
  slug: openinbox-io-receive-verification-code
  url: https://artifacts.apis.io/openinbox-io/skills/openinbox-io-receive-verification-code.md
slug: openinbox-io
tags:
- Company
- Email
- Temporary Email
- Disposable Email
- Email Testing
- QA Automation
- AI Agents
- MCP
- Webhook
- Privacy
website: https://openinbox.io/
---
