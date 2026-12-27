---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Platform hosting 469 MCP servers that expose APIs of popular SaaS tools across payments, CRM, messaging, healthcare, and DevOps.
  name: UsefulAPI MCP
  slug: usefulapi-mcp
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/usefulapi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/usefulapi-io/llms/usefulapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usefulapi-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/usefulapi-io/mcp/usefulapi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usefulapi-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/usefulapi-io/hosts/usefulapi-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usefulapi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/usefulapi-io/vendors/usefulapi-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usefulapi-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://usefulapi.io/category/media/
- group: auth
  href: https://artifacts.apis.io/usefulapi-io/security/usefulapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usefulapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usefulapi.io/
- group: company
  title: ''
  type: Blog
  url: https://usefulapi.io/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usefulapi.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usefulapi.io/terms/
- group: operate
  title: ''
  type: Support
  url: https://usefulapi.io/services/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usefulapi
- group: commercial
  href: https://artifacts.apis.io/usefulapi-io/terms/usefulapi-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/usefulapi-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/usefulapi-io/privacy/usefulapi-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/usefulapi-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/usefulapi-io/eligibility/usefulapi-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/usefulapi-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/usefulapi-io/ai-preferences/usefulapi-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/usefulapi-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/usefulapi-io/data-license/usefulapi-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/usefulapi-io-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: MCP endpoint https://api.usefulapi.io/api/mcp returns 403, indicating the API contract is behind authentication.
  evidence:
  - status: 403
    url: https://api.usefulapi.io/api/mcp
  reason: partner-login
  state: gated
created: '2026-10-29'
description: UsefulAPI provides a platform hosting 469 remote MCP servers that expose APIs of popular SaaS tools across payments, CRM, messaging, healthcare, and DevOps. Users can access these services via standardized endpoints with a free tier and paid plans, enabling rapid integration without managing individual vendor credentials.
image: https://usefulapi.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.usefulapi.io.
  name: usefulapi-io MCP Server
  slug: usefulapi-io-mcp-yml
modified: '2026-10-29'
name: usefulapi-io
nav: Providers
network: true
overview: 'usefulapi-io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Software-as-a-Service, API Hosting, and Developer Tools.


  usefulapi-io''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 35
rate_limits:
- limit_count: 0
  name: usefulapi-io Rate Limits
  slug: usefulapi-io-rate-limits
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.67
  coverage:
    artifact_dirs: 29
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 68.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    conformance: unknown
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/usefulapi-io/usefulapi-io-2026-11-03T145527.png
security:
- kind: authentication
  name: usefulapi-io Authentication
  slug: usefulapi-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: usefulapi-io Domain Security
  slug: usefulapi-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: usefulapi-io
tags:
- Company
- MCP
- Software-as-a-Service
- API Hosting
- Developer Tools
website: https://usefulapi.io/
---
