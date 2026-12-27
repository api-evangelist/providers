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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for planning and launching guaranteed and auction out-of-home (OOH) campaigns, placing insertion orders, submitting and scheduling creatives, and gathering in-flight delivery reporting. Authe
  name: AdQuick Partner API
  slug: adquick-partner-api
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://www.adquick.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.adquick.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.adquick.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.adquick.com/campaigns
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.adquick.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.adquick.com/
- group: operate
  title: ''
  type: Support
  url: https://help.adquick.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adquick
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adquick.com/privacy
- group: agent
  href: https://artifacts.apis.io/adquick/mcp/adquick-mcp.yml
  title: AdQuick MCP Server
  type: MCPServer
  url: mcp/adquick-mcp.yml
- group: auth
  href: https://artifacts.apis.io/adquick/authentication/adquick-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adquick-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adquick/scopes/adquick-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adquick-scopes.yml
- group: design
  href: https://artifacts.apis.io/adquick/errors/adquick-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adquick-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adquick/conventions/adquick-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adquick-conventions.yml
- group: design
  href: https://artifacts.apis.io/adquick/conformance/adquick-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adquick-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adquick/well-known/adquick-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adquick-well-known.yml
- group: auth
  href: https://artifacts.apis.io/adquick/security/adquick-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adquick-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/adquick/llms/adquick-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adquick-llms.txt
- group: build
  href: https://artifacts.apis.io/adquick/mcp/adquick-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/adquick-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/adquick/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/adquick/packages/adquick-packages.yml
  title: ''
  type: Packages
  url: packages/adquick-packages.yml
- group: design
  href: https://artifacts.apis.io/adquick/data-model/adquick-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adquick-data-model.yml
- group: operate
  href: https://artifacts.apis.io/adquick/rate-limits/adquick-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adquick-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adquick/plans/adquick-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adquick-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/adquick/lifecycle/adquick-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adquick-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/adquick/security/adquick-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/adquick-trust-center.yml
- group: other
  href: https://artifacts.apis.io/adquick/privacy/adquick-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adquick-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adquick/compliance/adquick-compliance.yml
  title: ''
  type: Attestations
  url: compliance/adquick-compliance.yml
created: '2026-07-17'
description: AdQuick is an intelligence and marketplace platform for out-of-home (OOH) advertising that lets advertisers plan, buy, execute, and measure billboard, transit, street-furniture, and programmatic digital-out-of-home (DOOH) campaigns across a network of 1,500+ media owners covering close to 100% of US OOH supply. AdQuick exposes a partner REST API (X-PARTNER-TOKEN authentication) at api.adquick.com for planning guaranteed and auction OOH campaigns, placing insertion orders, submitting and scheduling creatives, and pulling in-flight delivery reporting, plus a hosted Model Context Protocol (MCP) server (OAuth 2.0 + PKCE) at www.adquick.com/mcp that gives AI agents natural-language access to inventory discovery, campaign management, market analytics, exports, and programmatic DSP tooling. Backed by Initialized Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/adquick.png
layout: provider
mcp_servers:
- description: Search OOH inventory, manage campaigns, analyze markets, and generate reports across US out-of-home advertising through natural language. Distributed in the Claude Connectors Directory.
  name: AdQuick MCP Server
  slug: adquick-mcp-server
modified: '2026-08-13'
name: AdQuick
nav: Providers
network: true
overview: 'AdQuick is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Saas, Advertising, Out-of-Home Advertising, and Digital Out Of Home.


  AdQuick''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, and 22 more developer resources.'
plans:
- name: AdQuick Plans Pricing
  plan_count: 0
  slug: adquick-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: AdQuick Rate Limits
  slug: adquick-rate-limits
scopes:
- name: AdQuick Scopes
  scope_count: 6
  slug: adquick-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 26.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.91
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 28.9
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adquick/adquick-2026-07-25T181659.png
security:
- kind: authentication
  name: AdQuick Authentication
  slug: adquick-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: AdQuick Domain Security
  slug: adquick-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: AdQuick Trust Center
  slug: adquick-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Diagnose programmatic DSP pacing
  slug: adquick-diagnose-programmatic-pacing
  url: https://artifacts.apis.io/adquick/skills/adquick-diagnose-programmatic-pacing.md
- name: Size a market and set an OOH budget
  slug: adquick-market-planning-and-budget
  url: https://artifacts.apis.io/adquick/skills/adquick-market-planning-and-budget.md
- name: Plan and book an out-of-home campaign
  slug: adquick-plan-and-book-ooh-campaign
  url: https://artifacts.apis.io/adquick/skills/adquick-plan-and-book-ooh-campaign.md
slug: adquick
tags:
- Company
- Enterprise Saas
- Advertising
- Out-of-Home Advertising
- Digital Out Of Home
- Programmatic Advertising
- Media Buying
- Marketing
- MCP
website: https://www.adquick.com
---
