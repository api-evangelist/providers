---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    agent_card: conformant
    agent_skills: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Static hosting API for publishing files via PUT/POST, with optional TTL and plan limits.
  name: Deed.page API
  slug: deed-page-api
artifact_total: 8
asyncapis:
- description: ''
  name: Deed Page Webhooks
  slug: deed-page-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/deed-page/plans/deed-page-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deed-page-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/deed-page/asyncapi/deed-page-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/deed-page-webhooks.yml
- group: auth
  title: ''
  type: Security
  url: https://deed.page/acceptable-use
- group: auth
  href: https://artifacts.apis.io/deed-page/authentication/deed-page-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deed-page-authentication.yml
- group: design
  href: https://artifacts.apis.io/deed-page/conformance/deed-page-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deed-page-conformance.yml
- group: agent
  href: https://artifacts.apis.io/deed-page/llms/deed-page-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deed-page-llms.txt
- group: other
  href: https://artifacts.apis.io/deed-page/a2a/deed-page-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/deed-page-a2a.yml
- group: agent
  href: https://artifacts.apis.io/deed-page/mcp/deed-page-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deed-page-mcp.yml
- group: auth
  href: https://artifacts.apis.io/deed-page/well-known/deed-page-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deed-page-security.txt
- group: agent
  href: https://artifacts.apis.io/deed-page/well-known/deed-page-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deed-page-well-known.yml
- group: other
  href: https://artifacts.apis.io/deed-page/hosts/deed-page-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deed-page-hosts.yml
- group: other
  href: https://artifacts.apis.io/deed-page/vendors/deed-page-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deed-page-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://deed.page/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deed.page/terms
- group: operate
  title: ''
  type: Support
  url: https://deed.page/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.deed.page
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deed.page/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://deed.page/changelog
- group: auth
  href: https://artifacts.apis.io/deed-page/security/deed-page-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deed-page-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/deed-page/security/deed-page-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deed-page-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deed.page/
- group: docs
  title: ''
  type: Documentation
  url: https://deed.page/index.md
- group: docs
  title: ''
  type: APIReference
  url: https://deed.page/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://deed.page/
- group: company
  title: ''
  type: Blog
  url: https://deed.page/blog/rss.xml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://deed.page/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://deed.page/.well-known/skills/index.json
created: '2026-11-05'
description: Deed.page provides permanent static hosting for AI agents, allowing files to be published via a single PUT or POST to obtain a live HTTPS URL. No account, email, or signup is required, and sites remain permanent unless a TTL is set. Plans include Free, Hobby, and Pro tiers with varying site limits and pricing. The service is operated by Avatar 8 LLC.
finops:
- has_sources: true
  method: derived
  name: Deed.page Finops
  primary_unit: subscription
  service_category: ''
  slug: deed-page-finops
  template: false
layout: provider
mcp_servers:
- description: Remote MCP server at deed.page.
  name: Deed.page MCP Server
  slug: deed-page-mcp-yml
modified: '2026-11-05'
name: Deed.page
nav: Providers
network: true
overview: 'Deed.page is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hosting, Artificial Intelligence, Static Sites, File Hosting, and Cloud.


  The Deed.page catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Deed.page''s developer surface includes authentication, support, changelog, documentation, API reference, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: Deed.page Plans Pricing
  plan_count: 3
  slug: deed-page-plans-pricing
random_paper: 20
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    base: 45.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.35
  coverage:
    artifact_dirs: 19
    catalog_earned: 50.0
    catalog_earned_first_party: 12.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 41.2
    discoverability: 81.7
    operational_transparency: 45.2
  previous_composite: 48.4
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Deed.page Authentication
  slug: deed-page-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Deed.page Domain Security
  slug: deed-page-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Deed.page Vulnerability Disclosure
  slug: deed-page-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: deed-page
tags:
- Hosting
- Artificial Intelligence
- Static Sites
- File Hosting
- Cloud
- Free Tier
website: https://deed.page/
---
