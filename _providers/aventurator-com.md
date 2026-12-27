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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides MCP tools for searching restaurants and retrieving menus via Aventurator Gastro.
  name: Aventurator API
  slug: aventurator-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/aventurator-com/llms/aventurator-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aventurator-com-llms.txt
- group: build
  href: https://artifacts.apis.io/aventurator-com/mcp/aventurator-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aventurator-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aventurator-com/mcp/aventurator-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aventurator-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/aventurator-com/hosts/aventurator-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aventurator-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aventurator-com/vendors/aventurator-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aventurator-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aventurator.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aventurator.com/privacy
- group: auth
  href: https://artifacts.apis.io/aventurator-com/security/aventurator-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aventurator-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aventurator.com/
- group: commercial
  href: https://artifacts.apis.io/aventurator-com/terms/aventurator-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aventurator-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aventurator-com/privacy/aventurator-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aventurator-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aventurator-com/eligibility/aventurator-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aventurator-com-eligibility.yml
created: '2026-11-02'
description: Aventurator is a travel-focused web application that helps users discover and navigate points of interest in the Canary Islands, especially Lanzarote. It provides a card feed of places, allows users to stamp visited locations with photos, and generates a personalized trophy poster of their journey. The service is open to all for browsing, with optional accounts for saving trips and accessing premium features like Aventurator Gastro QR menus for partner restaurants.
examples:
- key_count: 3
  name: Aventurator Mcp Tools
  slug: aventurator-com-mcp-tools
image: https://www.aventurator.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.aventurator.com.
  name: Aventurator MCP Server
  slug: aventurator-com-mcp-yml
modified: '2026-11-02'
name: Aventurator
nav: Providers
network: true
overview: Aventurator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Adventure, Navigation, Mobile App, and Canary Islands.
random_paper: 15
rate_limits:
- limit_count: 0
  name: Aventurator Rate Limits
  slug: aventurator-com-rate-limits
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.22
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    conformance: unknown
    mcp: first-party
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
screenshot: https://apis.io/screenshots/aventurator-com/aventurator-com-2026-12-08T193450.png
security:
- kind: authentication
  name: Aventurator Authentication
  slug: aventurator-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Aventurator Domain Security
  slug: aventurator-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aventurator-com
tags:
- Travel
- Adventure
- Navigation
- Mobile App
- Canary Islands
website: https://aventurator.com/
---
