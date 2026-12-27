---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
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
  score: 20.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (connector) that lets Claude or ChatGPT look up and update an AveryIQ user's contacts, homes, deals, open houses and client events, add people (including a whole spreadsheet), save n
  name: AveryIQ MCP Server
  slug: averyiq-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/averyiq/plans/averyiq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/averyiq-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/averyiq/conventions/averyiq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/averyiq-conventions.yml
- group: auth
  href: https://artifacts.apis.io/averyiq/authentication/averyiq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/averyiq-authentication.yml
- group: auth
  href: https://artifacts.apis.io/averyiq/scopes/averyiq-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/averyiq-scopes.yml
- group: design
  href: https://artifacts.apis.io/averyiq/conformance/averyiq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/averyiq-conformance.yml
- group: agent
  href: https://artifacts.apis.io/averyiq/llms/averyiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/averyiq-llms.txt
- group: agent
  href: https://artifacts.apis.io/averyiq/well-known/averyiq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/averyiq-well-known.yml
- group: other
  href: https://artifacts.apis.io/averyiq/hosts/averyiq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/averyiq-hosts.yml
- group: build
  href: https://artifacts.apis.io/averyiq/integrations/averyiq-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/averyiq-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/averyiq/vendors/averyiq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/averyiq-vendors.yml
- group: auth
  href: https://artifacts.apis.io/averyiq/security/averyiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/averyiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://averyiq.com
- group: start
  title: ''
  type: GettingStarted
  url: https://averyiq.com/help/get-started
- group: operate
  title: ''
  type: Support
  url: https://averyiq.com/help
- group: start
  title: ''
  type: Login
  url: https://app.averyiq.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://averyiq.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://averyiq.com/terms
created: '2026-12-09'
description: AveryIQ makes Avery, an AI assistant for solo real estate agents and small teams. Avery remembers what each client said, tracks people and conversations, picks who is due for a follow-up each morning with a reason, and drafts the text message for the agent to review and send from their own phone number. Leads come in through open house QR sign-in, photographed sign-in sheets, forwarded lead emails, voice notes and KW Command import, delivered via an iPhone app (Android on Google Play), a web app and a Chrome extension. Backed by Y Combinator; pricing is shared on a demo call. No public developer API is documented on its site.
image: https://averyiq.com/favicon.svg
layout: provider
modified: '2026-12-09'
name: AveryIQ
nav: Providers
network: true
overview: 'AveryIQ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, CRM, Artificial Intelligence, and AI Assistant.


  AveryIQ''s developer surface includes authentication, getting-started guide, support, and 14 more developer resources.'
plans:
- name: AveryIQ Plans Pricing
  plan_count: 1
  slug: averyiq-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: AveryIQ Rate Limits
  slug: averyiq-rate-limits
scopes:
- name: AveryIQ Scopes
  scope_count: 2
  slug: averyiq-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 17.9
      score: 27.6
      weight: 0.15
    base: 26.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.52
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 0.0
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AveryIQ Authentication
  slug: averyiq-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AveryIQ Domain Security
  slug: averyiq-domain-security
  summary_line: TLSv1.3 · DMARC
slug: averyiq
tags:
- Company
- Real Estate
- CRM
- Artificial Intelligence
- AI Assistant
- Lead Generation
- Sales Follow-Up
- Y Combinator
website: https://averyiq.com
---
