---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    dynamic_client_registration: false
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://lp.getduckbill.com/blog
- group: company
  title: ''
  type: Website
  url: https://getduckbill.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getduckbill.com/platform
- group: docs
  title: ''
  type: Documentation
  url: https://getduckbill.com/platform
- group: agent
  href: https://artifacts.apis.io/duckbill/mcp/duckbill-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/duckbill-mcp.yml
- group: auth
  href: https://artifacts.apis.io/duckbill/authentication/duckbill-authentication.yml
  title: ''
  type: Authentication
  url: authentication/duckbill-authentication.yml
- group: auth
  href: https://artifacts.apis.io/duckbill/scopes/duckbill-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/duckbill-scopes.yml
- group: agent
  href: https://artifacts.apis.io/duckbill/well-known/duckbill-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/duckbill-well-known.yml
- group: auth
  href: https://artifacts.apis.io/duckbill/security/duckbill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duckbill-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/duckbill/llms/duckbill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/duckbill-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://research.getduckbill.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://getduckbill.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.getduckbill.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.getduckbill.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getduckbill.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getduckbill.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@getduckbill.com
- group: commercial
  href: https://artifacts.apis.io/duckbill/terms/duckbill-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/duckbill-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/duckbill/privacy/duckbill-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/duckbill-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/duckbill/eligibility/duckbill-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/duckbill-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/duckbill/data-license/duckbill-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/duckbill-data-license.yml
created: '2026-07-17'
description: 'Duckbill is an AI-plus-human task-completion service that executes the real-world errands people avoid: fighting refunds, disputes and billing errors, cancelling services, researching vendors and getting quotes, and booking appointments and reservations. It pairs AI planning with background-checked human "doers" who make the phone calls and handle the red tape, accepting requests by text, email, forwarded message, or app. Duckbill exposes this execution layer to AI agents through a hosted MCP (Model Context Protocol) server — "Connect to Claude" — plus platform API and CLI access, so developers can plug real human follow-through into any AI workflow. Backed by Forerunner Ventures, General Catalyst, and Uncork Capital.'
image: https://getduckbill.com/preview.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.getduckbill.com over HTTP requiring OAuth.
  name: Duckbill MCP Server
  slug: duckbill
modified: '2026-10-06'
name: Duckbill
nav: Providers
network: true
overview: 'Duckbill is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, AI Assistant, Personal Assistant, and Task Automation.


  Duckbill''s developer surface includes engineering blog, documentation, authentication, pricing, signup flow, support, and 15 more developer resources.'
random_paper: 2
scopes:
- name: Duckbill Scopes
  scope_count: 6
  slug: duckbill-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 17.9
      score: 24.4
      weight: 0.15
    base: 20.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.62
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 21.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/duckbill/duckbill-2026-07-25T212450.png
security:
- kind: authentication
  name: Duckbill Authentication
  slug: duckbill-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Duckbill Domain Security
  slug: duckbill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: duckbill
tags:
- Company
- Consumer
- AI Assistant
- Personal Assistant
- Task Automation
- Agents
- MCP
- Concierge
website: https://getduckbill.com
---
