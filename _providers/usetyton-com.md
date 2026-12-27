---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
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
  score: 25.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tyton MCP (Meta Conversions API) provides endpoints for free audit and setup at mcp.usetyton.com, supporting tools like begin_audit, audit_site, read_audit, record_audit_context, and record_audit.
  name: Tyton MCP API
  slug: tyton-mcp-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/usetyton-com/llms/usetyton-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usetyton-com-llms.txt
- group: build
  href: https://artifacts.apis.io/usetyton-com/mcp/usetyton-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/usetyton-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/usetyton-com/mcp/usetyton-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usetyton-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/usetyton-com/well-known/usetyton-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usetyton-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usetyton-com/hosts/usetyton-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usetyton-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usetyton-com/vendors/usetyton-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usetyton-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/usetyton-com/packages/usetyton-com-packages.yml
  title: ''
  type: SDKs
  url: packages/usetyton-com-packages.yml
- group: build
  href: https://artifacts.apis.io/usetyton-com/packages/usetyton-com-packages.yml
  title: ''
  type: Packages
  url: packages/usetyton-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/usetyton-com/security/usetyton-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usetyton-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usetyton.com/
- group: docs
  title: ''
  type: Documentation
  url: https://usetyton.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://usetyton.com/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://usetyton.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://usetyton.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usetyton.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usetyton.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://usetyton.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usetyton
- group: commercial
  href: https://artifacts.apis.io/usetyton-com/terms/usetyton-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/usetyton-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/usetyton-com/privacy/usetyton-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/usetyton-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/usetyton-com/eligibility/usetyton-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/usetyton-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/usetyton-com/ai-preferences/usetyton-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/usetyton-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/usetyton-com/data-license/usetyton-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/usetyton-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/usetyton/tyton-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/usetyton/tyton-openai-plugin
coverage:
  checked: '2026-10-31'
  detail: Documentation references an API at mcp.usetyton.com but no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://usetyton.com/docs/markdown/agents/tools
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Tyton is a Meta Pixel and Conversions API management platform that connects to AI agents to automate the setup, testing, and monitoring of Facebook tracking. It offers a free tier for one site with up to 10,000 events per month and paid plans for larger volumes, providing a dashboard, email support, and tools such as a Pixel checker. The service is operated by Kitra LLC under the brand Tyton and is hosted at usetyton.com.
image: https://usetyton.com/tyton-social-preview.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.usetyton.com requiring OAuth.
  name: usetyton-com MCP Server
  slug: usetyton-com-mcp-yml
modified: '2026-10-31'
name: usetyton-com
nav: Providers
network: true
overview: 'usetyton-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Meta Pixel, Conversions API, and Marketing.


  usetyton-com''s developer surface includes documentation, getting-started guide, pricing, signup flow, engineering blog, and 20 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 25.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.49
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: usetyton-com Domain Security
  slug: usetyton-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usetyton-com
tags:
- Company
- Artificial Intelligence
- Meta Pixel
- Conversions API
- Marketing
- Automation
website: https://usetyton.com/
---
