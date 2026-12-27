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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Sends electronic documents and messages over KakaoTalk AlimTalk, email and messenger using prebuilt quick-send sets and a recipient list. It covers listing sets, reading send context, sending, documen
  name: Jober Send API (OpenAPI v1)
  slug: send-api
- description: A REST API for sending KakaoTalk AlimTalk and email from raw text through campaigns. Endpoints cover readiness, templates, contact views, creating and patching campaigns, test-send, prepare-send and s
  name: Jober Free-form Send API (AI Agent API)
  slug: agent-api
- description: 'A read-only API that lets your server read the Jober contact list (GET /contact-views and GET /contacts with cursor paging) so you can keep member or student lists in sync. Requests authenticate with '
  name: Jober Contacts API
  slug: contacts-api
- description: A remote MCP server, authenticated with OAuth, that lets AI tools such as Claude and ChatGPT draft KakaoTalk AlimTalk and email messages, preview them, check the cost, and send or schedule them. A loc
  name: Jober KakaoTalk AlimTalk MCP Server
  slug: kakaotalk-alimtalk-mcp
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/jober-io/rate-limits/jober-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jober-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jober-io/plans/jober-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jober-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jober-io/changelog/jober-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jober-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/jober-io/conventions/jober-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/jober-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/jober-io/conventions/jober-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jober-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/jober-io/authentication/jober-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jober-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jober-io/scopes/jober-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jober-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/jober-io/lifecycle/jober-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/jober-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jober-io/lifecycle/jober-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jober-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jober-io/errors/jober-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/jober-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/jober-io/conformance/jober-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jober-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jober-io/llms/jober-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jober-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/jober-io/mcp/jober-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jober-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jober-io/well-known/jober-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jober-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/jober-io/hosts/jober-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jober-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/jober-io/integrations/jober-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/jober-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/jober-io/vendors/jober-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/jober-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/jober-io/packages/jober-io-packages.yml
  title: ''
  type: SDKs
  url: packages/jober-io-packages.yml
- group: build
  href: https://artifacts.apis.io/jober-io/packages/jober-io-packages.yml
  title: ''
  type: Packages
  url: packages/jober-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/jober-io/security/jober-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jober-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jober.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jober.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://jober.io/developers/mcp/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://api.jober.io/ai-agent/v2/public/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://jober.io/guides
- group: operate
  title: ''
  type: HelpCenter
  url: https://guide.jober.io/
- group: start
  title: ''
  type: APIConsole
  url: https://jober.io/developers/console
- group: company
  title: ''
  type: Blog
  url: https://blog.jober.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jober-lab
- group: commercial
  title: ''
  type: Pricing
  url: https://jober.io/tour/pricing
- group: start
  title: ''
  type: SignUp
  url: https://jober.io/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jober.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jober.io/privacy
created: '2026-12-25'
description: Jober (자버, jober.io) is a Korean business-communication service from 주식회사 자버 (Jober Inc., Seoul) offering KakaoTalk AlimTalk and email messaging, electronic contracts and document forms, HR management (attendance, payroll, leave) and CRM. Its developer portal documents a sending API (OpenAPI v1) for prebuilt message sets, a free-form sending API, a read-only contacts API, and a KakaoTalk AlimTalk MCP server (remote and the @joberhr/jober-mcp package) that lets AI tools such as Claude and ChatGPT draft, preview and send messages. Jober is not related to Jobber (getjobber.com).
image: https://s3-ap-northeast-2.amazonaws.com/jober-api-editor/uploads%2F1681179681657-space-wall-write-og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.jober.io over streamable HTTP requiring OAuth; 25 tools listed.
  name: Jober KakaoTalk AlimTalk MCP Server
  slug: jober-kakaotalk-alimtalk-mcp-server
modified: '2026-12-25'
name: Jober (자버)
nav: Providers
network: true
overview: 'Jober (자버) is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Kakao Talk, Alim Talk, Messaging, and Email.


  Jober (자버)''s developer surface includes changelog, authentication, API reference, getting-started guide, documentation, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: Jober (자버) Plans Pricing
  plan_count: 9
  slug: jober-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 13
  name: Jober (자버) Rate Limits
  slug: jober-io-rate-limits
scopes:
- name: Jober (자버) Scopes
  scope_count: 10
  slug: jober-io-scopes
  summary_line: 10 scopes
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 42.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.14
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 80.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Jober (자버) Authentication
  slug: jober-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Jober (자버) Domain Security
  slug: jober-io-domain-security
  summary_line: TLSv1.3
slug: jober-io
tags:
- Company
- Kakao Talk
- Alim Talk
- Messaging
- Email
- Electronic Contracts
- HR Management
- CRM
- MCP
- South Korea
website: https://jober.io/
---
