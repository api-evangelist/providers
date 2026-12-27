---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: LotsMail Agentic Access
  operation_count: 36
  slug: lotsmail-to-agentic-access
  summary_line: 36 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lotsmail.to
  baseurl_source: declared
  description: REST API for LotsMail business email - list mailboxes, read, search and update threads, write and send drafts, reply, check send status, manage contacts and group addresses, domain setup, billing chec
  name: LotsMail API
  slug: lotsmail-to-lotsmail-api
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/lotsmail-to/rate-limits/lotsmail-to-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lotsmail-to-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lotsmail-to/json-ld/lotsmail-to-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lotsmail-to-context.jsonld
- group: design
  href: https://artifacts.apis.io/lotsmail-to/data-model/lotsmail-to-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lotsmail-to-data-model.yml
- group: design
  href: https://artifacts.apis.io/lotsmail-to/errors/lotsmail-to-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lotsmail-to-error-codes.yml
- group: build
  href: https://artifacts.apis.io/lotsmail-to/mcp/lotsmail-to-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lotsmail-to-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/lotsmail-to/integrations/lotsmail-to-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lotsmail-to-integration-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://api.lotsmail.to/llms.txt
- group: auth
  href: https://artifacts.apis.io/lotsmail-to/scopes/lotsmail-to-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lotsmail-to-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lotsmail-to/well-known/lotsmail-to-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsmail-to-www-security.txt
- group: agent
  href: https://artifacts.apis.io/lotsmail-to/agentic-access/lotsmail-to-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lotsmail-to-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lotsmail-to/plans/lotsmail-to-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lotsmail-to-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lotsmail-to/rules/lotsmail-to-rules.yml
  title: ''
  type: Spectral
  url: rules/lotsmail-to-rules.yml
- group: design
  href: https://artifacts.apis.io/lotsmail-to/vocabulary/lotsmail-to-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lotsmail-to-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lotsmail-to/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/lotsmail-to/changelog/lotsmail-to-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lotsmail-to-changelog.yml
- group: design
  href: https://artifacts.apis.io/lotsmail-to/conventions/lotsmail-to-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lotsmail-to-conventions.yml
- group: design
  href: https://artifacts.apis.io/lotsmail-to/conventions/lotsmail-to-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lotsmail-to-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: design
  href: https://artifacts.apis.io/lotsmail-to/errors/lotsmail-to-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lotsmail-to-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lotsmail-to/conformance/lotsmail-to-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lotsmail-to-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lotsmail-to/llms/lotsmail-to-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lotsmail-to-llms.txt
- group: auth
  href: https://artifacts.apis.io/lotsmail-to/well-known/lotsmail-to-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsmail-to-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsmail-to/well-known/lotsmail-to-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsmail-to-security.txt
- group: agent
  href: https://artifacts.apis.io/lotsmail-to/well-known/lotsmail-to-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lotsmail-to-well-known.yml
- group: other
  href: https://artifacts.apis.io/lotsmail-to/hosts/lotsmail-to-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lotsmail-to-hosts.yml
- group: other
  href: https://artifacts.apis.io/lotsmail-to/vendors/lotsmail-to-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lotsmail-to-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.lotsmail.to/
- group: start
  title: ''
  type: Sandbox
  url: https://lotsmail.to/console
- group: commercial
  title: ''
  type: Pricing
  url: https://lotsmail.to/pricing
- group: start
  title: ''
  type: Login
  url: https://api.lotsmail.to/login
- group: docs
  title: ''
  type: Documentation
  url: https://api.lotsmail.to/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lotsmail.to/changelog
- group: company
  title: ''
  type: Blog
  url: https://lotsmail.to/blog
- group: auth
  href: https://artifacts.apis.io/lotsmail-to/authentication/lotsmail-to-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lotsmail-to-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lotsmail-to/security/lotsmail-to-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lotsmail-to-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lotsmail-to/security/lotsmail-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lotsmail-to-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lotsmail.to/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lotstech.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lotstech.com/privacy-policy
- group: operate
  title: ''
  type: HelpCenter
  url: https://lotsmail.to/help
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.lotstech.com/api
created: '2026-11-17'
description: LotsMail (https://lotsmail.to) is business email on your own domain for your whole team, priced per domain, with unlimited mailboxes, addresses and teammates and a full browser inbox. It is built to be run from the AI agent you already use - a remote MCP server at api.lotsmail.to/mcp (Streamable HTTP, OAuth 2.1 with PKCE and dynamic client registration, listed in the official MCP Registry) and a REST API described by a published OpenAPI 3.1 contract - with per-mailbox agent permissions and sending off until the user enables it. LotsMail is a product of LotsTech AI Solutions Private Limited (LotsTech).
image: https://lotsmail.to/og-image.png
jsonld:
- class_count: 1
  name: Lotsmail To Context
  property_count: 2
  slug: lotsmail-to-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.lotsmail.to requiring OAuth; 36 tools listed.
  name: LotsMail MCP server
  slug: lotsmail-mcp-server
modified: '2026-12-18'
name: LotsMail
nav: Providers
network: true
overview: 'LotsMail publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Business, Software-as-a-Service, Artificial Intelligence, and Communications.


  The LotsMail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsMail''s developer surface includes API reference, changelog, support, sandbox, pricing, documentation, engineering blog, and 34 more developer resources.'
plans:
- name: LotsMail Plans Pricing
  plan_count: 7
  slug: lotsmail-to-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 37
  name: LotsMail Rate Limits
  slug: lotsmail-to-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: LotsMail API Rules
  rule_count: 70
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 1
  slug: lotsmail-to-rules
scopes:
- name: LotsMail Scopes
  scope_count: 6
  slug: lotsmail-to-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.23
      facet: regulatory
      mean: 15.1
      score: 36.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.86
  coverage:
    artifact_dirs: 27
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 58.1
    discoverability: 85.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lotsmail-to/lotsmail-to-2026-12-08T225355.png
security:
- kind: authentication
  name: LotsMail Authentication
  slug: lotsmail-to-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: LotsMail Domain Security
  slug: lotsmail-to-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsMail Vulnerability Disclosure
  slug: lotsmail-to-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: lotsmail-to-create-contact
  slug: lotsmail-to-create-contact
  url: https://artifacts.apis.io/lotsmail-to/skills/lotsmail-to-create-contact.md
- name: lots-mail
  slug: lotsmail-to-lots-mail
  url: https://artifacts.apis.io/lotsmail-to/skills/lotsmail-to-lots-mail.md
slug: lotsmail-to
tags:
- Email
- Business
- Software-as-a-Service
- Artificial Intelligence
- Communications
website: https://lotsmail.to/
---
