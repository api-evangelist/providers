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
    agent_card: conformant
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/altixia-com/security/altixia-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/altixia-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/altixia-com/authentication/altixia-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/altixia-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/altixia-com/llms/altixia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altixia-com-llms.txt
- group: other
  href: https://artifacts.apis.io/altixia-com/a2a/altixia-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/altixia-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/altixia-com/mcp/altixia-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/altixia-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/altixia-com/well-known/altixia-com-sign-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/altixia-com-sign-security.txt
- group: auth
  href: https://artifacts.apis.io/altixia-com/well-known/altixia-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/altixia-com-security.txt
- group: auth
  href: https://artifacts.apis.io/altixia-com/well-known/altixia-com-id-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/altixia-com-id-security.txt
- group: auth
  href: https://artifacts.apis.io/altixia-com/well-known/altixia-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/altixia-com-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/altixia-com/well-known/altixia-com-altixia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/altixia-com-altixia-security.txt
- group: agent
  href: https://artifacts.apis.io/altixia-com/well-known/altixia-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/altixia-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/altixia-com/hosts/altixia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/altixia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/altixia-com/vendors/altixia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/altixia-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://altixia.com/mentions-legales
- group: operate
  title: ''
  type: Support
  url: https://books.altixia.com/en/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://books.altixia.com/confidentialite/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.altixia.com/
- group: auth
  href: https://artifacts.apis.io/altixia-com/security/altixia-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/altixia-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/altixia-com/security/altixia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altixia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://books.altixia.com
- group: commercial
  title: ''
  type: Pricing
  url: https://books.altixia.com/#pricing
- group: company
  title: ''
  type: Blog
  url: https://altixia.com/blog
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://altixia.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://books.altixia.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://books.altixia.com/mcp
  - status: 200
    url: https://books.altixia.com
  reason: partner-login
  state: gated
created: '2026-11-21'
description: Altixia LLC provides AI‑enhanced bookkeeping and financial services through its AltiBooks platform. Offering real‑time balances, invoicing with payment links, automated tax filings, and multilingual support, the service integrates with banking, Stripe, Wise, and other financial tools. Plans start at $199 per month, targeting startups to enterprise groups, with optional add‑ons and dedicated support.
image: https://books.altixia.com/assets/og-fr.png
layout: provider
mcp_servers:
- description: Remote MCP server at books.altixia.com requiring OAuth.
  name: Altixia LLC MCP Server
  slug: altixia-com-mcp-yml
modified: '2026-11-21'
name: Altixia LLC
nav: Providers
network: true
overview: 'Altixia LLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bookkeeping, Artificial Intelligence, Financial Services, Software-as-a-Service, and Multilingual.


  Altixia LLC''s developer surface includes authentication, support, documentation, pricing, engineering blog, and 19 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 17.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.18
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/altixia-com/altixia-com-2026-12-08T192045.png
security:
- kind: authentication
  name: Altixia LLC Authentication
  slug: altixia-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Altixia LLC Domain Security
  slug: altixia-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Altixia LLC Vulnerability Disclosure
  slug: altixia-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: altixia-books
  slug: altixia-com-books
  url: https://artifacts.apis.io/altixia-com/skills/altixia-com-books.md
slug: altixia-com
tags:
- Bookkeeping
- Artificial Intelligence
- Financial Services
- Software-as-a-Service
- Multilingual
website: https://books.altixia.com
---
