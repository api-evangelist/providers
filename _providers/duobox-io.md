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
  - scopes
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hosted remote Model Context Protocol server that lets MCP clients such as Claude, ChatGPT, Cursor, VS Code and Codex read and send mail, work shared inboxes, manage skills, aliases and forwarding, sch
  name: Duobox MCP Server
  slug: duobox-mcp-server
- baseURL: https://api.duobox.io
  baseurl_source: declared
  description: Free, keyless JSON endpoints behind the Duobox web tools - domain email check (MX, SPF, DKIM, DMARC with suggested fixes), email address validation (syntax, MX, disposable, free mailbox), email blackl
  name: Duobox Tools API
  slug: duobox-tools-api
artifact_total: 19
common:
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://duobox.io/en/privacidad
- group: other
  title: ''
  type: Subprocessors
  url: https://duobox.io/en/privacidad
- group: other
  title: ''
  type: DataResidency
  url: https://duobox.io/en/privacidad
- group: operate
  href: https://artifacts.apis.io/duobox-io/rate-limits/duobox-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/duobox-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/duobox-io/plans/duobox-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/duobox-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/duobox-io/rules/duobox-io-rules.yml
  title: ''
  type: Spectral
  url: rules/duobox-io-rules.yml
- group: design
  href: https://artifacts.apis.io/duobox-io/json-ld/duobox-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/duobox-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/duobox-io/vocabulary/duobox-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/duobox-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/duobox-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/duobox-io/data-model/duobox-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/duobox-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/duobox-io/changelog/duobox-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/duobox-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/duobox-io/conventions/duobox-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/duobox-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/duoboxio/duobox-mcp/blob/HEAD/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/duobox-io/security/duobox-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/duobox-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/duobox-io/authentication/duobox-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/duobox-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/duobox-io/scopes/duobox-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/duobox-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/duobox-io/lifecycle/duobox-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/duobox-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/duobox-io/errors/duobox-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/duobox-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/duobox-io/errors/duobox-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/duobox-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/duobox-io/conformance/duobox-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/duobox-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/duobox-io/overlays/duobox-io-tools-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/duobox-io-tools-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/duobox-io/llms/duobox-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/duobox-io-llms.txt
- group: build
  href: https://artifacts.apis.io/duobox-io/mcp/duobox-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/duobox-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/duobox-io/mcp/duobox-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/duobox-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/duobox-io/well-known/duobox-io-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/duobox-io-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/duobox-io/well-known/duobox-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/duobox-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/duobox-io/hosts/duobox-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/duobox-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/duobox-io/integrations/duobox-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/duobox-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/duobox-io/vendors/duobox-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/duobox-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/duobox-io/security/duobox-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duobox-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://duobox.io/
- group: docs
  title: ''
  type: Documentation
  url: https://duobox.io/en/tools
- group: company
  title: ''
  type: Blog
  url: https://duobox.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://duobox.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://duobox.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://duobox.io/privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://duobox.io/terminos
- group: operate
  title: ''
  type: Support
  url: https://duobox.io/en/soporte
- group: start
  title: ''
  type: SignUp
  url: https://app.duobox.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.duobox.io/sign-in
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/duoboxio
- group: other
  title: ''
  type: X
  url: https://x.com/duoboxio
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@DuoBoxio
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/duobox.io
created: '2026-12-24'
description: Duobox is business email on your own domain for teams and their AI agents, with shared inboxes, aliases, a calendar in every inbox and multiple domains per account, free to start and priced per person. Agents connect through a hosted remote MCP server at mcp.duobox.io that signs in with OAuth 2.1 and PKCE against the user's Duobox mail account, with granular mail, calendar and company scopes and a propose-then-confirm pattern for sending mail and inviting outside guests. Duobox also publishes free, keyless JSON tools at api.duobox.io for domain email checks (MX, SPF, DKIM, DMARC), email address validation, blacklist checks, DNS propagation lookups, WHOIS/RDAP lookups and public IP lookup.
image: https://duobox.io/brand/og-en.png
json_schemas:
- name: GetToolsBlacklistCheckResponse
  property_count: 10
  slug: duobox-io-get-tools-blacklist-check-response
- name: GetToolsDnsLookupResponse
  property_count: 9
  slug: duobox-io-get-tools-dns-lookup-response
- name: GetToolsEmailCheckResponse
  property_count: 9
  slug: duobox-io-get-tools-email-check-response
- name: GetToolsEmailValidateResponse
  property_count: 8
  slug: duobox-io-get-tools-email-validate-response
- name: GetToolsMyIpResponse
  property_count: 3
  slug: duobox-io-get-tools-my-ip-response
- name: GetToolsWhoisResponse
  property_count: 14
  slug: duobox-io-get-tools-whois-response
jsonld:
- class_count: 6
  name: Duobox Io Context
  property_count: 40
  slug: duobox-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.duobox.io over streamable HTTP requiring OAuth; 41 tools listed.
  name: Duobox MCP Server
  slug: io-duobox-mail
modified: '2026-12-25'
name: Duobox
nav: Providers
network: true
overview: 'Duobox is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Tools API, and 1 more. Tagged areas include Company, Email, Business Email, Shared Inbox, and Calendar.


  The Duobox catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Duobox''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, support, signup flow, and 37 more developer resources.'
plans:
- name: Duobox Plans Pricing
  plan_count: 3
  slug: duobox-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Duobox Rate Limits
  slug: duobox-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Duobox API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: duobox-io-rules
scopes:
- name: Duobox Scopes
  scope_count: 11
  slug: duobox-io-scopes
  summary_line: 11 scopes
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.43
      facet: regulatory
      mean: 15.1
      score: 51.3
      weight: 0.15
    base: 43.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.56
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 29.7
    discoverability: 85.0
    operational_transparency: 52.4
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
    score: 51.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Duobox Authentication
  slug: duobox-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Duobox Domain Security
  slug: duobox-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Duobox Vulnerability Disclosure
  slug: duobox-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: check-domain-email-deliverability
  slug: duobox-io-check-domain-email-deliverability
  url: https://artifacts.apis.io/duobox-io/skills/duobox-io-check-domain-email-deliverability.md
- name: validate-email-address
  slug: duobox-io-validate-email-address
  url: https://artifacts.apis.io/duobox-io/skills/duobox-io-validate-email-address.md
slug: duobox-io
tags:
- Company
- Email
- Business Email
- Shared Inbox
- Calendar
- MCP
- AI Agents
- DNS
- Email Deliverability
- Domains
website: https://duobox.io/
---
