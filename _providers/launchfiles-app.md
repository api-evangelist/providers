---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
    mcp_registry_listing: hosted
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Launchfiles provides a platform for app developers to acquire paying customers, offering tools like drift checks, design UX radar, SEO radar, and checkout verification.
  name: Launchfiles API
  slug: launchfiles-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/launchfiles-app/plans/launchfiles-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launchfiles-app-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://launchfiles.app/support
- group: other
  href: https://artifacts.apis.io/launchfiles-app/a2a/launchfiles-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/launchfiles-app-a2a.yml
- group: build
  href: https://artifacts.apis.io/launchfiles-app/mcp/launchfiles-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/launchfiles-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/launchfiles-app/mcp/launchfiles-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/launchfiles-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/launchfiles-app/well-known/launchfiles-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/launchfiles-app-security.txt
- group: agent
  href: https://artifacts.apis.io/launchfiles-app/well-known/launchfiles-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/launchfiles-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/launchfiles-app/hosts/launchfiles-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/launchfiles-app-hosts.yml
- group: auth
  href: https://artifacts.apis.io/launchfiles-app/security/launchfiles-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/launchfiles-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/launchfiles-app/security/launchfiles-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchfiles-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://launchfiles.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://launchfiles.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://launchfiles.app/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://launchfiles.app/pricing
- group: operate
  title: ''
  type: Support
  url: https://launchfiles.app/support
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known hosts.
  evidence:
  - status: 200
    url: https://launchfiles.app/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Launchfiles provides a platform that helps app developers acquire their first paying customers by offering tools such as drift checks, design UX radar, SEO radar, and checkout verification. The service includes free public URL checks, paid workspace features, and integrates with Stripe for billing. It emphasizes privacy, collecting only necessary data and allowing users to request export or deletion.
layout: provider
mcp_servers:
- description: Remote MCP server at launchfiles.app.
  name: Launchfiles MCP Server
  slug: launchfiles-app-mcp-yml
modified: '2026-11-14'
name: Launchfiles
nav: Providers
network: true
overview: 'Launchfiles is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Marketing, Customer Acquisition, and No-Code.


  Launchfiles'' developer surface includes pricing, support, and 13 more developer resources.'
plans:
- name: Launchfiles Plans Pricing
  plan_count: 5
  slug: launchfiles-app-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 19.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/launchfiles-app/launchfiles-app-2026-12-08T224014.png
security:
- kind: domain-security
  name: Launchfiles Domain Security
  slug: launchfiles-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Launchfiles Vulnerability Disclosure
  slug: launchfiles-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: launchfiles-app
tags:
- Company
- Software-as-a-Service
- Marketing
- Customer Acquisition
- No-Code
website: https://launchfiles.app/
---
