---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - scopes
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 110
  human_in_the_loop: 3
  name: Athenous Agentic Access
  operation_count: 183
  slug: athenous-io-agentic-access
  summary_line: 183 operations · 110 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: Hosted remote MCP server that connects AI assistants to an Athenous workspace over OAuth to read posts, campaigns, inbox and analytics, run Spy analyses and save confirmed post drafts. It cannot publi
  name: Athenous MCP Server
  slug: athenous-mcp
- baseURL: https://public-api.athenous.io
  baseurl_source: declared
  description: Workspace-bound keys (`ath_live_…`) and MCP OAuth grants. Posts, content generation, campaigns, ad sets, ads, the bound workspace, stock search, YouTube trends, automations, inbox, and connections. Fi
  name: Athenous Public API v1 API
  slug: athenous-io-public-api-v1-api
artifact_total: 22
common:
- group: auth
  title: ''
  type: Security
  url: https://app.athenous.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/athenous-io/security/athenous-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/athenous-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/athenous-io/agentic-access/athenous-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/athenous-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/athenous-io/rate-limits/athenous-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/athenous-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/athenous-io/plans/athenous-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/athenous-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/athenous-io/rules/athenous-io-rules.yml
  title: ''
  type: Spectral
  url: rules/athenous-io-rules.yml
- group: design
  href: https://artifacts.apis.io/athenous-io/json-ld/athenous-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/athenous-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/athenous-io/vocabulary/athenous-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/athenous-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/athenous-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/athenous-io/data-model/athenous-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/athenous-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/athenous-io/cli/athenous-io-cli.yml
  title: ''
  type: CLI
  url: cli/athenous-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/athenous-io/changelog/athenous-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/athenous-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/athenous-io/conventions/athenous-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/athenous-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/athenous-io/conventions/athenous-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/athenous-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/athenous-io/scopes/athenous-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/athenous-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.athenous.io/
- group: design
  href: https://artifacts.apis.io/athenous-io/lifecycle/athenous-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/athenous-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/athenous-io/errors/athenous-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/athenous-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/athenous-io/conformance/athenous-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/athenous-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/athenous-io/overlays/athenous-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/athenous-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/athenous-io/llms/athenous-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/athenous-io-llms.txt
- group: build
  href: https://artifacts.apis.io/athenous-io/mcp/athenous-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/athenous-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/athenous-io/mcp/athenous-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/athenous-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/athenous-io/well-known/athenous-io-auth-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/athenous-io-auth-security.txt
- group: auth
  href: https://artifacts.apis.io/athenous-io/well-known/athenous-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/athenous-io-app-security.txt
- group: auth
  href: https://artifacts.apis.io/athenous-io/well-known/athenous-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/athenous-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/athenous-io/well-known/athenous-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/athenous-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/athenous-io/hosts/athenous-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/athenous-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/athenous-io/integrations/athenous-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/athenous-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/athenous-io/vendors/athenous-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/athenous-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/athenous-io/packages/athenous-io-packages.yml
  title: ''
  type: SDKs
  url: packages/athenous-io-packages.yml
- group: build
  href: https://artifacts.apis.io/athenous-io/packages/athenous-io-packages.yml
  title: ''
  type: Packages
  url: packages/athenous-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/athenous-io/authentication/athenous-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/athenous-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/athenous-io/security/athenous-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/athenous-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://athenous.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.athenous.io/
- group: docs
  title: ''
  type: Documentation
  url: https://athenous.io/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.athenous.io/reference.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.athenous.io/guides.html
- group: operate
  title: ''
  type: Support
  url: https://athenous.io/help/
- group: company
  title: ''
  type: Blog
  url: https://athenous.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Athenous
- group: commercial
  title: ''
  type: Pricing
  url: https://athenous.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.athenous.io/register
- group: start
  title: ''
  type: Login
  url: https://app.athenous.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://athenous.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://athenous.io/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.athenous.io/changelog.html
- group: operate
  title: ''
  type: Contact
  url: https://athenous.io/contact/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://athenous.io/privacy-policy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://athenous.io/privacy-policy/
created: '2026-12-24'
description: 'Athenous is an AI marketing workspace for agencies and in-house teams: each client gets its own workspace for social posts, paid ad campaigns, a social inbox, automation rules and reporting, with AI drafting and people approving what goes live. Its Public API v1 at public-api.athenous.io uses workspace-bound, scoped ath_live_ keys to manage posts, campaigns, ad sets and ads, inbox items, connections, automation rules and webhooks, Lab content generation and Spy competitor analysis, and a hosted remote MCP server at mcp.athenous.io lets assistants such as Claude, ChatGPT and Cursor read results and save confirmed drafts over OAuth.'
image: https://athenous.io/assets/og-image.png
json_schemas:
- name: CampaignBulkJob
  property_count: 19
  slug: athenous-io-campaign-bulk-job
- name: V1BrandVoice
  property_count: 17
  slug: athenous-io-v1-brand-voice
- name: V1Campaign
  property_count: 11
  slug: athenous-io-v1-campaign
- name: V1ContentCaptionsResult
  property_count: 20
  slug: athenous-io-v1-content-captions-result
- name: V1ContentCaptions
  property_count: 15
  slug: athenous-io-v1-content-captions
- name: V1ContentGenerate
  property_count: 10
  slug: athenous-io-v1-content-generate
jsonld:
- class_count: 110
  name: Athenous Io Context
  property_count: 318
  slug: athenous-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.athenous.io over streamable HTTP requiring OAuth; 52 tools listed.
  name: Athenous MCP
  slug: athenous-mcp
modified: '2026-12-24'
name: Athenous
nav: Providers
network: true
overview: 'Athenous publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network, including Public API v1 API, and 1 more. Tagged areas include Company, Marketing, Social Media, Advertising, and Marketing Automation.


  The Athenous catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Athenous'' developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 44 more developer resources.'
plans:
- name: Athenous Plans Pricing
  plan_count: 6
  slug: athenous-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Athenous Rate Limits
  slug: athenous-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Athenous API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 8
  slug: athenous-io-rules
scopes:
- name: Athenous Scopes
  scope_count: 23
  slug: athenous-io-scopes
  summary_line: 23 scopes
score:
  band: strong
  composite: 61.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.85
      facet: regulatory
      mean: 15.1
      score: 47.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.74
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 33.8
    developer_ergonomics: 73.8
    discoverability: 85.0
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: first-party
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
    score: 47.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Athenous Authentication
  slug: athenous-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Athenous Domain Security
  slug: athenous-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Athenous Vulnerability Disclosure
  slug: athenous-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: athenous-io-competitor-spy-brief
  slug: athenous-io-competitor-spy-brief
  url: https://artifacts.apis.io/athenous-io/skills/athenous-io-competitor-spy-brief.md
- name: athenous-io-draft-and-publish-post
  slug: athenous-io-draft-and-publish-post
  url: https://artifacts.apis.io/athenous-io/skills/athenous-io-draft-and-publish-post.md
- name: athenous-io-review-campaign-performance
  slug: athenous-io-review-campaign-performance
  url: https://artifacts.apis.io/athenous-io/skills/athenous-io-review-campaign-performance.md
- name: athenous-io-subscribe-webhook
  slug: athenous-io-subscribe-webhook
  url: https://artifacts.apis.io/athenous-io/skills/athenous-io-subscribe-webhook.md
slug: athenous-io
tags:
- Company
- Marketing
- Social Media
- Advertising
- Marketing Automation
- Agencies
- Artificial Intelligence
- MCP
website: https://athenous.io/
---
