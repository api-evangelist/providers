---
access_model:
  confidence: high
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MailAfiniti's own hosted remote MCP (Model Context Protocol) server, built into every mailbox on every plan. An AI app such as Claude, ChatGPT or Grok Bot adds https://mcp.mailafiniti.io/mcp as a remo
  name: MailAfiniti Email MCP Server
  slug: mailafiniti-email-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/mailafiniti-io/rate-limits/mailafiniti-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mailafiniti-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mailafiniti-io/plans/mailafiniti-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailafiniti-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailafiniti-io/conventions/mailafiniti-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailafiniti-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mailafiniti-io/security/mailafiniti-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mailafiniti-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mailafiniti-io/authentication/mailafiniti-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailafiniti-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/mailafiniti-io/lifecycle/mailafiniti-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mailafiniti-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mailafiniti-io/conformance/mailafiniti-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailafiniti-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailafiniti-io/llms/mailafiniti-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailafiniti-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mailafiniti-io/mcp/mailafiniti-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mailafiniti-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mailafiniti-io/well-known/mailafiniti-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mailafiniti-io-security.txt
- group: agent
  href: https://artifacts.apis.io/mailafiniti-io/well-known/mailafiniti-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailafiniti-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailafiniti-io/hosts/mailafiniti-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mailafiniti-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mailafiniti-io/integrations/mailafiniti-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mailafiniti-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mailafiniti-io/vendors/mailafiniti-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mailafiniti-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://mailafiniti.com/
- group: auth
  href: https://artifacts.apis.io/mailafiniti-io/security/mailafiniti-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mailafiniti-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mailafiniti-io/security/mailafiniti-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailafiniti-io-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://mailafiniti.com/help/getting-started
- group: operate
  title: ''
  type: Support
  url: https://mailafiniti.com/helpandsupport
- group: company
  title: ''
  type: Blog
  url: https://mailafiniti.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://mailafiniti.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.mailafiniti.io/join
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailafiniti.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailafiniti.com/privacy-policy
- group: company
  title: ''
  type: About
  url: https://mailafiniti.com/about
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://mailafiniti.com/legal/sla
- group: agent
  title: ''
  type: LLMsTxt
  url: https://mailafiniti.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mailafiniti
- group: other
  title: ''
  type: X
  url: https://x.com/MailAfiniti
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Mailafiniti
created: '2026-12-25'
description: MailAfiniti is a business email hosting service for small businesses, freelancers and agencies, offering custom-domain mailboxes over standard IMAP, SMTP and CalDAV/CardDAV with guided MX, SPF, DKIM and DMARC setup, webmail, calendar and contacts sync, and on higher plans free migration and daily backups. Every mailbox can connect to AI apps such as Claude, ChatGPT and Grok Bot through MailAfiniti's own remote MCP (Model Context Protocol) server, which lets an approved app search and read mail, organize messages and draft sends that await user approval. It is operated by INDUS DIGITAL VENTURES LLC (Wyoming, United States), doing business as MailAfiniti, founded in 2024, with mail infrastructure hosted in Germany (EU). The mailafiniti.io domain redirects to mailafiniti.com.
image: https://mailafiniti.com/og-image.png
layout: provider
mcp_servers:
- description: MailAfiniti's own hosted remote MCP server, built into every mailbox on every plan. An AI app (Claude, ChatGPT, Grok Bot or any client supporting remote MCP connectors with sign-in) adds the URL and s
  name: MailAfiniti Email MCP Server
  slug: mailafiniti-email-mcp-server
modified: '2026-12-25'
name: MailAfiniti
nav: Providers
network: true
overview: 'MailAfiniti is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Email Hosting, Business Email, and Custom Domain Email.


  MailAfiniti''s developer surface includes authentication, getting-started guide, support, engineering blog, pricing, signup flow, YouTube channel, and 23 more developer resources.'
plans:
- name: MailAfiniti Plans Pricing
  plan_count: 4
  slug: mailafiniti-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: MailAfiniti Rate Limits
  slug: mailafiniti-io-rate-limits
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 32.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.99
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 28.6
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MailAfiniti Authentication
  slug: mailafiniti-io-authentication
  summary_line: mcp-remote-sign-in · 1 scheme
- kind: domain-security
  name: MailAfiniti Domain Security
  slug: mailafiniti-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MailAfiniti Vulnerability Disclosure
  slug: mailafiniti-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mailafiniti-io
tags:
- Company
- Email
- Email Hosting
- Business Email
- Custom Domain Email
- Deliverability
- MCP
- AI Agents
website: https://mailafiniti.com/
---
