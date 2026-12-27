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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Atomic Mail API provides JMAP‑compatible endpoints for sending, receiving, and managing email, with webhook notifications and custom domain support.
  name: Atomic Mail API
  slug: atomic-mail-api
artifact_total: 5
asyncapis:
- description: ''
  name: Atomicmail Webhooks
  slug: atomicmail-webhooks
common:
- group: design
  href: https://artifacts.apis.io/atomicmail/asyncapi/atomicmail-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/atomicmail-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/atomicmail/authentication/atomicmail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atomicmail-authentication.yml
- group: agent
  href: https://artifacts.apis.io/atomicmail/llms/atomicmail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atomicmail-llms.txt
- group: agent
  href: https://artifacts.apis.io/atomicmail/mcp/atomicmail-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atomicmail-mcp.yml
- group: agent
  href: https://artifacts.apis.io/atomicmail/well-known/atomicmail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atomicmail-well-known.yml
- group: other
  href: https://artifacts.apis.io/atomicmail/hosts/atomicmail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atomicmail-hosts.yml
- group: other
  href: https://artifacts.apis.io/atomicmail/vendors/atomicmail-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atomicmail-vendors.yml
- group: build
  href: https://artifacts.apis.io/atomicmail/packages/atomicmail-packages.yml
  title: ''
  type: SDKs
  url: packages/atomicmail-packages.yml
- group: build
  href: https://artifacts.apis.io/atomicmail/packages/atomicmail-packages.yml
  title: ''
  type: Packages
  url: packages/atomicmail-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.atomicmail.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.atomicmail.ai/getting-started
- group: auth
  href: https://artifacts.apis.io/atomicmail/security/atomicmail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomicmail-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atomicmail.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.atomicmail.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atomicmail.ai/terms-of-service-agents
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atomicmail.ai/privacy-policy-for-agents
- group: company
  title: ''
  type: Blog
  url: https://atomicmail.ai/blog
coverage:
  checked: '2026-12-02'
  detail: Documentation pages are served as markdown twins but the API spec is not machine‑readable.
  evidence:
  - status: 200
    url: https://docs.atomicmail.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Atomic Mail provides an email inbox service tailored for AI agents, offering a JMAP‑compatible JSON over HTTPS API that enables developers to create, receive, and manage email messages programmatically. The platform supports custom domains, real‑time webhook notifications, and integrates with the Atomic Mail MCP for streamlined agent skill deployment. No credit‑card or CAPTCHA is required, and the service is accessible from any language or runtime via standard HTTP clients.
image: https://cdn.prod.website-files.com/6a8c361632bf5337f349adcc/6ab4d04f2fa71ee3c817a74d_Email-for-ai.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.atomicmail.ai.
  name: Atomic Mail MCP Server
  slug: atomicmail-mcp-yml
modified: '2026-12-02'
name: Atomic Mail
nav: Providers
network: true
overview: 'Atomic Mail is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Artificial Intelligence, JMAP, and Inbox.


  The Atomic Mail catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Atomic Mail''s developer surface includes authentication, changelog, getting-started guide, documentation, engineering blog, and 12 more developer resources.'
random_paper: 16
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 30.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.83
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 41.9
    discoverability: 66.7
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atomicmail/atomicmail-2026-12-08T193206.png
security:
- kind: authentication
  name: Atomic Mail Authentication
  slug: atomicmail-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Atomic Mail Domain Security
  slug: atomicmail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atomicmail
tags:
- Email
- Artificial Intelligence
- JMAP
- Inbox
website: https://atomicmail.ai/
---
