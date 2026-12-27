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
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Frontlatch Agentic Access
  operation_count: 12
  slug: frontlatch-com-agentic-access
  summary_line: 12 operations · 9 acting
api_count: 1
apis:
- baseURL: https://frontlatch.com
  baseurl_source: declared
  description: The Tools API from Frontlatch — 12 operation(s) for tools.
  name: Frontlatch Tools API
  slug: frontlatch-com-tools-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/frontlatch-com/capabilities/frontlatch-com-capability-edges.yml
  title: Frontlatch Business Capability Map
  type: CapabilityMap
  url: capabilities/frontlatch-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/frontlatch-com/agentic-access/frontlatch-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frontlatch-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/frontlatch-com/plans/frontlatch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frontlatch-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/frontlatch-com/rules/frontlatch-com-rules.yml
  title: ''
  type: Spectral
  url: rules/frontlatch-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/frontlatch-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/frontlatch-com/conventions/frontlatch-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/frontlatch-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/frontlatch-com/conventions/frontlatch-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/frontlatch-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/frontlatch-com/authentication/frontlatch-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frontlatch-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/frontlatch-com/errors/frontlatch-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/frontlatch-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/frontlatch-com/conformance/frontlatch-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frontlatch-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frontlatch-com/llms/frontlatch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frontlatch-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/frontlatch-com/mcp/frontlatch-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/frontlatch-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/frontlatch-com/well-known/frontlatch-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/frontlatch-com-security.txt
- group: agent
  href: https://artifacts.apis.io/frontlatch-com/well-known/frontlatch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frontlatch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/frontlatch-com/hosts/frontlatch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frontlatch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/frontlatch-com/vendors/frontlatch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frontlatch-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://frontlatch.com/terms
- group: auth
  title: ''
  type: Security
  url: https://frontlatch.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://frontlatch.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://frontlatch.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://frontlatch.com/media/hero/hero-720.mp4
- group: start
  title: ''
  type: Login
  url: https://frontlatch.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://frontlatch.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://frontlatch.com/app/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://frontlatch.com/docs/developer-quickstart
- group: auth
  href: https://artifacts.apis.io/frontlatch-com/security/frontlatch-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/frontlatch-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/frontlatch-com/security/frontlatch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontlatch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frontlatch.com/
created: '2026-11-08'
description: Frontlatch builds the equaliser of the agentic era, enabling small businesses to expose AI‑driven booking actions through a unified API. By scanning websites and providing a claim‑and‑switch model, Frontlatch lets owners control when AI agents can book services, ensuring consent and seamless integration. The platform offers tools for businesses to manage bookings, track actions, and integrate with AI assistants, aiming to democratize access to AI‑enabled commerce for all local enterprises.
image: https://frontlatch.com/opengraph-image?8227045bc94a0366
layout: provider
mcp_servers:
- description: Remote MCP server at frontlatch.com.
  name: Frontlatch MCP Server
  slug: frontlatch-com-mcp-yml
modified: '2026-11-08'
name: Frontlatch
nav: Providers
network: true
overview: 'Frontlatch publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Tools API. Tagged areas include Company, Artificial Intelligence, Booking, Small Business, and Automation.


  The Frontlatch catalog on APIs.io includes 1 Spectral governance ruleset.


  Frontlatch''s developer surface includes authentication, pricing, documentation, getting-started guide, and 24 more developer resources.'
plans:
- name: Frontlatch Plans Pricing
  plan_count: 3
  slug: frontlatch-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Frontlatch API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: frontlatch-com-rules
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.32
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 43.6
    discoverability: 86.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/frontlatch-com/frontlatch-com-2026-12-08T210918.png
security:
- kind: authentication
  name: Frontlatch Authentication
  slug: frontlatch-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Frontlatch Domain Security
  slug: frontlatch-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Frontlatch Vulnerability Disclosure
  slug: frontlatch-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: frontlatch-com-book-service
  slug: frontlatch-com-book-service
  url: https://artifacts.apis.io/frontlatch-com/skills/frontlatch-com-book-service.md
slug: frontlatch-com
tags:
- Company
- Artificial Intelligence
- Booking
- Small Business
- Automation
website: https://frontlatch.com/
---
