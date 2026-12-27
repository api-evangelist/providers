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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: RelayMCP Agentic Access
  operation_count: 20
  slug: relaymcp-net-agentic-access
  summary_line: 20 operations · 6 acting
api_count: 1
apis:
- baseURL: https://www.relaymcp.net/api/v1
  baseurl_source: declared
  description: Available mail domains.
  name: RelayMCP Domains API
  slug: relaymcp-net-domains-api
- baseURL: https://www.relaymcp.net/api/v1
  baseurl_source: declared
  description: Server-sent event stream.
  name: RelayMCP Events API
  slug: relaymcp-net-events-api
- baseURL: https://www.relaymcp.net/api/v1
  baseurl_source: declared
  description: Create and inspect inboxes.
  name: RelayMCP Inboxes API
  slug: relaymcp-net-inboxes-api
- baseURL: https://www.relaymcp.net/api/v1
  baseurl_source: declared
  description: Account-owned short links and click analytics.
  name: RelayMCP Links API
  slug: relaymcp-net-links-api
- baseURL: https://www.relaymcp.net/api/v1
  baseurl_source: declared
  description: List, read, and inspect received messages.
  name: RelayMCP Messages API
  slug: relaymcp-net-messages-api
- baseURL: https://www.relaymcp.net/api/v1
  baseurl_source: declared
  description: Signed webhook endpoints and delivery history.
  name: RelayMCP Webhooks API
  slug: relaymcp-net-webhooks-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/relaymcp-net/agentic-access/relaymcp-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/relaymcp-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/relaymcp-net/rules/relaymcp-net-rules.yml
  title: ''
  type: Spectral
  url: rules/relaymcp-net-rules.yml
- group: design
  href: https://artifacts.apis.io/relaymcp-net/json-ld/relaymcp-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/relaymcp-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/relaymcp-net/vocabulary/relaymcp-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/relaymcp-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/relaymcp-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/relaymcp-net/data-model/relaymcp-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/relaymcp-net-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.relaymcp.net/terms
- group: design
  href: https://artifacts.apis.io/relaymcp-net/errors/relaymcp-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/relaymcp-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/relaymcp-net/conformance/relaymcp-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relaymcp-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/relaymcp-net/llms/relaymcp-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relaymcp-net-llms.txt
- group: auth
  href: https://artifacts.apis.io/relaymcp-net/well-known/relaymcp-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/relaymcp-net-security.txt
- group: agent
  href: https://artifacts.apis.io/relaymcp-net/well-known/relaymcp-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relaymcp-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/relaymcp-net/hosts/relaymcp-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/relaymcp-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/relaymcp-net/vendors/relaymcp-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/relaymcp-net-vendors.yml
- group: build
  href: https://artifacts.apis.io/relaymcp-net/packages/relaymcp-net-packages.yml
  title: ''
  type: Packages
  url: packages/relaymcp-net-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.relaymcp.net/status
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@relaymcp/sdk
- group: auth
  href: https://artifacts.apis.io/relaymcp-net/authentication/relaymcp-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/relaymcp-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/relaymcp-net/security/relaymcp-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/relaymcp-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/relaymcp-net/security/relaymcp-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relaymcp-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.relaymcp.net
- group: docs
  title: ''
  type: Documentation
  url: https://www.relaymcp.net/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.relaymcp.net/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://www.relaymcp.net/docs
- group: operate
  title: ''
  type: Support
  url: https://www.relaymcp.net/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.relaymcp.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.relaymcp.net/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.relaymcp.net/postman
created: '2026-12-21'
description: RelayMCP provides a free temporary email inbox service without timers, offering both public and private inboxes, domain management, and developer tools. Users can generate disposable email addresses for sign‑ups, receive verification codes, and access messages via a web interface or API. The platform includes collections, extensions, and a Chrome extension for OTP handling, as well as SDKs for TypeScript and Python. It emphasizes privacy, with no expiration on private inboxes and HTML sanitization for incoming mail.
image: https://www.relaymcp.net/social/v1/en/home.png
json_schemas:
- name: CreateLinkRequest
  property_count: 7
  slug: relaymcp-net-create-link-request
- name: LinkPage
  property_count: 4
  slug: relaymcp-net-link-page
- name: LinkStats
  property_count: 11
  slug: relaymcp-net-link-stats
- name: ShortLink
  property_count: 13
  slug: relaymcp-net-short-link
- name: UpdateLinkRequest
  property_count: 5
  slug: relaymcp-net-update-link-request
- name: WebhookDelivery
  property_count: 10
  slug: relaymcp-net-webhook-delivery
jsonld:
- class_count: 20
  name: Relaymcp Net Context
  property_count: 74
  slug: relaymcp-net-context
layout: provider
modified: '2026-12-21'
name: RelayMCP
nav: Providers
network: true
overview: 'RelayMCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Domains API, Events API, Inboxes API, and 3 more. Tagged areas include Company, Email, and Inbox.


  The RelayMCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RelayMCP''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 23 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: RelayMCP API Rules
  rule_count: 69
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 5
  slug: relaymcp-net-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.87
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 57.6
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RelayMCP Authentication
  slug: relaymcp-net-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: RelayMCP Domain Security
  slug: relaymcp-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RelayMCP Vulnerability Disclosure
  slug: relaymcp-net-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: relaymcp-net-create-link-and-view-stats
  slug: relaymcp-net-create-link-and-view-stats
  url: https://artifacts.apis.io/relaymcp-net/skills/relaymcp-net-create-link-and-view-stats.md
- name: relaymcp-net-inbox-management
  slug: relaymcp-net-inbox-management
  url: https://artifacts.apis.io/relaymcp-net/skills/relaymcp-net-inbox-management.md
slug: relaymcp-net
tags:
- Company
- Email
- Inbox
website: https://www.relaymcp.net
---
