---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: open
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public, no-auth Model Context Protocol server (JSON-RPC 2.0 over POST) that creates shared countdown timer links, agenda links, README badges and describes existing CountLink links. It documents four '
  name: CountLink MCP Server
  slug: countlink-mcp-server
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/countlink-app/integrations/countlink-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/countlink-app-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/countlink-app/plans/countlink-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/countlink-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/countlink-app/components/countlink-app-components.yml
  title: ''
  type: Components
  url: components/countlink-app-components.yml
- group: design
  href: https://artifacts.apis.io/countlink-app/conventions/countlink-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/countlink-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/countlink-app/authentication/countlink-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/countlink-app-authentication.yml
- group: agent
  href: https://artifacts.apis.io/countlink-app/llms/countlink-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/countlink-app-llms.txt
- group: build
  href: https://artifacts.apis.io/countlink-app/mcp/countlink-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/countlink-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/countlink-app/mcp/countlink-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/countlink-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/countlink-app/hosts/countlink-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/countlink-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/countlink-app/vendors/countlink-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/countlink-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/countlink-app/security/countlink-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/countlink-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://countlink.app/
- group: docs
  title: ''
  type: Documentation
  url: https://countlink.app/guides/
- group: operate
  title: ''
  type: Support
  url: https://countlink.app/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://countlink.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://countlink.app/privacy
- group: commercial
  href: https://artifacts.apis.io/countlink-app/terms/countlink-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/countlink-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/countlink-app/privacy/countlink-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/countlink-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/countlink-app/eligibility/countlink-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/countlink-app-eligibility.yml
created: '2026-11-04'
description: CountLink (countlink.app) is a free, shareable countdown timer web app built and maintained by the independent developer behind brunofk.dev. It encodes the countdown's end timestamp directly into the shared link, so every device that opens the link, QR code or join code shows the same countdown without an account, a backend server or a viewer limit. It targets classrooms, exams, meetings, webinars, workshops, standups, OBS streams, game nights and auctions, and offers embeds, README badges, calendar export, in-browser WebMCP tools and a public no-auth Model Context Protocol server at https://countlink.app/mcp for AI assistants.
image: https://countlink.app/assets/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at countlink.app; 4 tools listed.
  name: CountLink MCP Server
  slug: countlink
modified: '2026-11-04'
name: CountLink
nav: Providers
network: true
overview: 'CountLink is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Countdown Timer, Shared Timer, Productivity, and Education.


  CountLink''s developer surface includes authentication, documentation, support, and 16 more developer resources.'
plans:
- name: CountLink Plans Pricing
  plan_count: 1
  slug: countlink-app-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: CountLink Rate Limits
  slug: countlink-app-rate-limits
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 18.4
      score: 15.2
      weight: 0.15
    base: 21.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.08
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 21.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CountLink Authentication
  slug: countlink-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CountLink Domain Security
  slug: countlink-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: countlink-app
tags:
- Company
- Countdown Timer
- Shared Timer
- Productivity
- Education
- Meetings
- MCP
- Web App
website: https://countlink.app/
---
