---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: View.com.au Agentic Access
  operation_count: 3
  slug: view-com-au-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: A publicly reachable, unauthenticated Model Context Protocol server (streamable HTTP, serverInfo name "view-com-au-mcp-server" version 1.0.0, protocol 2024-11-05) exposing three tools over View.com.au
  name: View.com.au Property MCP Server
  slug: view-com-au-property-mcp-server
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/view-com-au/rate-limits/view-com-au-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/view-com-au-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://view.com.au/news/rss.xml
- group: auth
  href: https://artifacts.apis.io/view-com-au/authentication/view-com-au-authentication.yml
  title: ''
  type: Authentication
  url: authentication/view-com-au-authentication.yml
- group: design
  href: https://artifacts.apis.io/view-com-au/conformance/view-com-au-conformance.yml
  title: ''
  type: Conformance
  url: conformance/view-com-au-conformance.yml
- group: design
  href: https://artifacts.apis.io/view-com-au/lifecycle/view-com-au-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/view-com-au-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/view-com-au/llms/view-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/view-com-au-llms.txt
- group: agent
  href: https://artifacts.apis.io/view-com-au/skills/_index.yml
  title: Agent skills index
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/view-com-au/skills/view-com-au-property-search.md
  title: Search Australian property listings on View.com.au
  type: AgentSkill
  url: skills/view-com-au-property-search.md
- group: agent
  href: https://artifacts.apis.io/view-com-au/skills/view-com-au-listing-detail.md
  title: Retrieve a full View.com.au listing
  type: AgentSkill
  url: skills/view-com-au-listing-detail.md
- group: agent
  href: https://artifacts.apis.io/view-com-au/skills/view-com-au-off-market-lookup.md
  title: Look up an off-market property on View.com.au
  type: AgentSkill
  url: skills/view-com-au-off-market-lookup.md
- group: auth
  href: https://artifacts.apis.io/view-com-au/security/view-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/view-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://view.com.au/
- group: company
  title: ''
  type: Website
  url: https://www.viewmediagroup.com.au/
- group: company
  title: ''
  type: About
  url: https://view.com.au/who-we-are/
- group: company
  title: ''
  type: Blog
  url: https://view.com.au/news/
- group: operate
  title: ''
  type: Support
  url: https://view.com.au/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://view.com.au/frequently-asked-questions/
- group: start
  title: ''
  type: SignUp
  url: https://view.com.au/agency-hub/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://view.com.au/terms-of-use/
- group: commercial
  title: Customer terms and conditions
  type: TermsOfService
  url: https://view.com.au/customer-terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://view.com.au/privacy-policy/
- group: other
  title: ''
  type: Sitemap
  url: https://view.com.au/sitemap.xml
- group: other
  title: ''
  type: Robots
  url: https://view.com.au/robots.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/realestateview
- group: commercial
  href: https://artifacts.apis.io/view-com-au/terms/view-com-au-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/view-com-au-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/view-com-au/privacy/view-com-au-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/view-com-au-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/view-com-au/eligibility/view-com-au-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/view-com-au-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/view-com-au/ai-preferences/view-com-au-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/view-com-au-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/view-com-au/data-license/view-com-au-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/view-com-au-data-license.yml
created: '2026-07-26'
description: View.com.au is an Australian residential property portal operated by View Media Group Pty Ltd (ACN 619 657 680) through view.com.au Pty Ltd (ACN 088 369 395), based in Victoria. It is the challenger portal to the REA Group / Domain duopoly, carrying for-sale, for-rent and sold listings, agency and agent profiles, Victorian sales and auction results, off-market "Property 360" property records with price estimates and planning/zoning overlays, plus home loans and editorial. Its API posture is unusual and worth stating precisely. The company publishes no developer portal, no OpenAPI, and no self-serve API program, and every HTML page on view.com.au sits behind DataDome bot protection that returns HTTP 403 to non-browser clients — yet it operates a completely public, unauthenticated Model Context Protocol server at https://mcp.view.com.au/mcp that returns live listing data to any anonymous agent. The human web is closed to machines while the agent surface is wide open. RESO plays
  no part here. RESO is a US National Association of REALTORS construct, and the RESO certified-organizations directory lists no Australian organizations at all.
examples:
- key_count: 6
  name: View.com.au Mcp Tool Calls
  slug: view-com-au-mcp-tool-calls
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/view-com-au.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.view.com.au over HTTP; 3 tools listed.
  name: View.com.au MCP server manifest
  slug: view-com-au-mcp-server
- description: ''
  name: tools/list, harvested verbatim
  slug: tools-list-harvested-verbatim
- description: ''
  name: initialize, harvested verbatim
  slug: initialize-harvested-verbatim
modified: '2026-10-06'
name: View.com.au
nav: Providers
network: true
overview: 'View.com.au is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Australia, Property Listings, Property Portal, and PropTech.


  View.com.au''s developer surface includes authentication, engineering blog, support, signup flow, and 25 more developer resources.'
random_paper: 26
rate_limits:
- limit_count: 1
  name: View.com.au Rate Limits
  slug: view-com-au-rate-limits
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 25.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.2
  coverage:
    artifact_dirs: 23
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 7.8
    developer_ergonomics: 20.3
    discoverability: 75.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 26.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/view-com-au/view-com-au-2026-10-11T194156.png
security:
- kind: authentication
  name: View.com.au Authentication
  slug: view-com-au-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: View.com.au Domain Security
  slug: view-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Retrieve a full View.com.au listing
  slug: view-com-au-listing-detail
  url: https://artifacts.apis.io/view-com-au/skills/view-com-au-listing-detail.md
- name: Look up an off-market property on View.com.au
  slug: view-com-au-off-market-lookup
  url: https://artifacts.apis.io/view-com-au/skills/view-com-au-off-market-lookup.md
- name: Search Australian property listings on View.com.au
  slug: view-com-au-property-search
  url: https://artifacts.apis.io/view-com-au/skills/view-com-au-property-search.md
slug: view-com-au
tags:
- Real Estate
- Australia
- Property Listings
- Property Portal
- PropTech
- Rentals
- Off-Market Property Data
- MCP
- Agent-Native
website: https://view.com.au/
---
