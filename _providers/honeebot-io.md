---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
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
- description: 'Remote, read-only Model Context Protocol server for cruise · honeefy: find bookable cruises, show recommended offers as cards, advisor opinion on one offer, cruise line and ship profiles, port facts a'
  name: honee – cruise · honeefy MCP Server
  slug: cruise-mcp
artifact_total: 6
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.honeebot.io/
- group: operate
  href: https://artifacts.apis.io/honeebot-io/rate-limits/honeebot-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/honeebot-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/honeebot-io/plans/honeebot-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/honeebot-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/honeebot-io/conventions/honeebot-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/honeebot-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/honeebot-io/sandbox/honeebot-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/honeebot-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/honeebot-io/authentication/honeebot-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/honeebot-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/honeebot-io/conformance/honeebot-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/honeebot-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/honeebot-io/llms/honeebot-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/honeebot-io-llms.txt
- group: other
  href: https://artifacts.apis.io/honeebot-io/hosts/honeebot-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/honeebot-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/honeebot-io/integrations/honeebot-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/honeebot-io-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://honeebot.io/
- group: auth
  href: https://artifacts.apis.io/honeebot-io/security/honeebot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honeebot-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://app.honeebot.io/mcp/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://www.honeepot.com/mcp/anleitung
- group: start
  title: ''
  type: Login
  url: https://app.honeebot.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.honeebot.io/trial/konto
- group: commercial
  title: ''
  type: Pricing
  url: https://www.honeepot.com/lizenzen
- group: operate
  title: ''
  type: Support
  url: https://www.honeepot.com/faq?zg=interessent&lang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.honeepot.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.honeepot.com/nutzungsbedingungen
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.honeepot.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.honeepot.com/privacy
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://www.honeepot.com/barrierefreiheit
created: '2026-12-25'
description: honee is an AI cruise and travel advisor built by honeepot GmbH (Hamburg) that cruise lines and travel agencies embed as a chat on their own website. This record covers the public remote MCP server for cruise · honeefy (honeepot's own cruise brand), which lets Claude, ChatGPT and other MCP clients search live, bookable sea and river cruise offers, show offer cards, get the advisor's opinion on an offer, and look up cruise line, ship, port and booking-protection facts. The server is read-only and open (no login by default); booking happens on the provider's offer page.
layout: provider
mcp_servers:
- description: Remote MCP server at app.honeebot.io; 7 tools listed.
  name: honee – cruise · honeefy MCP server
  slug: honeebot-cruise
modified: '2026-12-25'
name: Honee – cruise · honeefy
nav: Providers
network: true
overview: 'Honee – cruise · honeefy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Cruises, AI Assistant, MCP, and Tourism.


  Honee – cruise · honeefy''s developer surface includes sandbox, authentication, documentation, getting-started guide, signup flow, pricing, support, and 16 more developer resources.'
plans:
- name: Honee – cruise · honeefy Plans Pricing
  plan_count: 3
  slug: honeebot-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Honee – cruise · honeefy Rate Limits
  slug: honeebot-io-rate-limits
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 17.9
      score: 30.9
      weight: 0.15
    base: 34.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 55.0
    catalog_earned_first_party: 20.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 71.7
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Honee – cruise · honeefy Authentication
  slug: honeebot-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Honee – cruise · honeefy Domain Security
  slug: honeebot-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: honeebot-io
tags:
- Travel
- Cruises
- AI Assistant
- MCP
- Tourism
- Booking
- Germany
website: https://honeebot.io/
---
