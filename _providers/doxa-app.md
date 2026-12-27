---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/doxa-app/plans/doxa-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doxa-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/doxa-app/llms/doxa-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doxa-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/doxa-app/mcp/doxa-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/doxa-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/doxa-app/well-known/doxa-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doxa-app-security.txt
- group: agent
  href: https://artifacts.apis.io/doxa-app/well-known/doxa-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doxa-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/doxa-app/hosts/doxa-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doxa-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/doxa-app/vendors/doxa-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doxa-app-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://doxa.app/blog/way/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doxa.app/terms
- group: auth
  title: ''
  type: Security
  url: https://doxa.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doxa.app/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://doxa.app/grace/media
- group: start
  title: ''
  type: Login
  url: https://doxa.app/app/login
- group: auth
  href: https://artifacts.apis.io/doxa-app/security/doxa-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/doxa-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/doxa-app/security/doxa-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doxa-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doxa.app/
- group: docs
  title: ''
  type: Documentation
  url: https://doxa.app/about
- group: commercial
  title: ''
  type: Pricing
  url: https://doxa.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://doxa.app/blog/
- group: commercial
  href: https://artifacts.apis.io/doxa-app/terms/doxa-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doxa-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doxa-app/privacy/doxa-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doxa-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/doxa-app/eligibility/doxa-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doxa-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/doxa-app/ai-preferences/doxa-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/doxa-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/doxa-app/data-license/doxa-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/doxa-app-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://doxa.app/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 200
    url: https://doxa.app/mcp/v1
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Doxa is a prophetic encouragement app that provides Bible resources, courses, and community features for churches, youth leaders, and individuals seeking spiritual growth. The platform offers a range of tools including daily devotionals, AI‑driven Christian insights, and a marketplace of grace‑focused content. It aims to help users hear, prophesy, record, test, remember, and trust in their faith journey through an engaging mobile and web experience.
image: https://doxa.app/images/og-image.png?v=852cca4faf
layout: provider
mcp_servers:
- description: Remote MCP server at doxa.app.
  name: doxa-app MCP Server
  slug: doxa-app-mcp-yml
modified: '2026-10-30'
name: doxa-app
nav: Providers
network: true
overview: 'doxa-app is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Faith, Community, Mobile App, Bible Resources, and Prophetic.


  doxa-app''s developer surface includes documentation, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: doxa-app Plans Pricing
  plan_count: 2
  slug: doxa-app-plans-pricing
random_paper: 34
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 26.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.26
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 70.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/doxa-app/doxa-app-2026-11-03T131008.png
security:
- kind: domain-security
  name: doxa-app Domain Security
  slug: doxa-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: doxa-app Vulnerability Disclosure
  slug: doxa-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: doxa-app
tags:
- Faith
- Community
- Mobile App
- Bible Resources
- Prophetic
website: https://doxa.app/
---
