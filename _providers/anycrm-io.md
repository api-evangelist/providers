---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 25.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted Model Context Protocol server (streamable HTTP) that lets Claude, Codex and other AI assistants act on a user''s anyCRM account with that user''s rights: companies and modules, clients, services '
  name: anyCRM MCP Server
  slug: anycrm-mcp-server
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/anycrm-io/well-known/anycrm-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anycrm-io-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/anycrm-io/plans/anycrm-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anycrm-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/anycrm-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anycrm-io/conventions/anycrm-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anycrm-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/anycrm-io/authentication/anycrm-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anycrm-io-authentication.yml
- group: other
  href: https://artifacts.apis.io/anycrm-io/hosts/anycrm-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/anycrm-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/anycrm-io/integrations/anycrm-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/anycrm-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/anycrm-io/security/anycrm-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anycrm-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anycrm.io/
- group: operate
  title: ''
  type: HelpCenter
  url: https://anycrm.io/en/wiki/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kvlkstudio
- group: start
  title: ''
  type: SignUp
  url: https://app.anycrm.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.anycrm.io/auth
- group: operate
  title: ''
  type: Support
  url: https://anycrm.io/en/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anycrm.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anycrm.io/terms/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://anycrm.io/en/delete-account/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://anycrm.io/mcp
  - status: 401
    url: https://api.anycrm.io/mcp
  - status: 200
    url: https://anycrm.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: anyCRM is a cloud CRM built by KVLK Studio for small businesses in Ukraine — beauty salons and studios, coffee shops, cafés and restaurants, and shops. It keeps clients, bookings, orders, products and stock, finances and sole-trader (FOP) taxes in one workspace, priced per module in UAH, with integrations for Checkbox fiscal receipts, monobank and LiqPay payments, Nova Poshta and Ukrposhta delivery, Prom.ua, Rozetka and WooCommerce. Its agent surface is a hosted, OAuth-protected MCP server listed in the official MCP registry, with Claude Code and Codex plugins and a published Agent Skill; no public REST API is documented.
image: https://anycrm.io/assets/img/meta.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.anycrm.io over streamable HTTP requiring OAuth; 110 tools listed.
  name: anyCRM MCP Server
  slug: io-anycrm-anycrm
modified: '2026-12-24'
name: anyCRM
nav: Providers
network: true
overview: 'anyCRM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRM, Small Business, Appointments, and Point-of-Sale.


  anyCRM''s developer surface includes authentication, signup flow, support, and 14 more developer resources.'
plans:
- name: anyCRM Plans Pricing
  plan_count: 14
  slug: anycrm-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: anyCRM Rate Limits
  slug: anycrm-io-rate-limits
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 24.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.35
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 68.3
    operational_transparency: 4.8
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: anyCRM Authentication
  slug: anycrm-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: anyCRM Domain Security
  slug: anycrm-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: anycrm
  slug: anycrm-io-anycrm-provider-skill
  url: https://artifacts.apis.io/anycrm-io/skills/anycrm-io-anycrm-provider-skill.md
slug: anycrm-io
tags:
- Company
- CRM
- Small Business
- Appointments
- Point-of-Sale
- E-Commerce
- MCP
- Ukraine
website: https://anycrm.io/
---
