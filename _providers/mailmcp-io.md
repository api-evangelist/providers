---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/mailmcp-io/plans/mailmcp-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailmcp-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mailmcp-io/changelog/mailmcp-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mailmcp-io-changelog.yml
- group: agent
  href: https://artifacts.apis.io/mailmcp-io/llms/mailmcp-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailmcp-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mailmcp-io/well-known/mailmcp-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailmcp-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailmcp-io/hosts/mailmcp-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailmcp-io-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://mailmcp.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://mailmcp.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://mailmcp.io/docs/app
- group: auth
  href: https://artifacts.apis.io/mailmcp-io/security/mailmcp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailmcp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailmcp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mailmcp.io/en/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://mailmcp.io/en/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://mailmcp.io/en/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailmcp.io/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailmcp.io/en/legal/privacy
coverage:
  checked: '2026-11-18'
  detail: Documentation is provided as HTML pages without a downloadable OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://mailmcp.io/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MailMCP provides an AI‑powered email automation platform that connects any IMAP/SMTP mailbox to large language model assistants such as Claude, ChatGPT, Cursor, and others via the open Model Context Protocol (MCP). Hosted in France with ISO‑27001‑certified datacenters, it offers GDPR‑compliant, end‑to‑end encrypted email reading, drafting, sending and organization without requiring installation or long‑term contracts. The service targets enterprises, freelancers and SMBs, delivering enterprise‑grade AI capabilities at SaaS subscription prices, with a focus on security, privacy and data sovereignty.
image: https://mailmcp.io/logo-mailmcp-io.png
layout: provider
modified: '2026-11-18'
name: MailMCP
nav: Providers
network: true
overview: 'MailMCP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Artificial Intelligence, Automation, Software-as-a-Service, and GDPR.


  MailMCP''s developer surface includes changelog, getting-started guide, documentation, pricing, and 11 more developer resources.'
plans:
- name: MailMCP Plans Pricing
  plan_count: 12
  slug: mailmcp-io-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 25.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.79
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 25.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mailmcp-io/mailmcp-io-2026-12-08T225808.png
security:
- kind: domain-security
  name: MailMCP Domain Security
  slug: mailmcp-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mailmcp-io
tags:
- Email
- Artificial Intelligence
- Automation
- Software-as-a-Service
- GDPR
website: https://mailmcp.io/
---
