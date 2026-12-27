---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PropertyLabs provides building permit and construction intelligence via its platform.
  name: PropertyLabs API
  slug: propertylabs-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/propertylabs-org/llms/propertylabs-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propertylabs-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/propertylabs-org/mcp/propertylabs-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/propertylabs-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/propertylabs-org/well-known/propertylabs-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propertylabs-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/propertylabs-org/hosts/propertylabs-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/propertylabs-org-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://propertylabs.org/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://propertylabs.org/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://propertylabs.org/resources/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://propertylabs.org/resources/developers
- group: auth
  href: https://artifacts.apis.io/propertylabs-org/security/propertylabs-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propertylabs-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://propertylabs.org/
- group: docs
  title: ''
  type: Documentation
  url: https://propertylabs.org/docs
- group: docs
  title: ''
  type: APIReference
  url: https://propertylabs.org/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://accounts.propertylabs.org/pricing
- group: start
  title: ''
  type: Login
  url: https://accounts.propertylabs.org/sign-in
coverage:
  checked: '2026-11-22'
  detail: Docs page https://propertylabs.org/docs is a large HTML guide without machine‑readable API spec.
  evidence:
  - status: 200
    url: https://propertylabs.org/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: PropertyLabs provides building permit and construction intelligence, aggregating municipal permit data, project details, applicants, and contractors across Canada, the U.S., Europe, Australia, and New Zealand. Their platform enables developers, investors, and construction professionals to search permits, analyze market trends, and gain insights into real‑estate development and construction activity.
image: https://propertylabs.org/propertylabs-social-preview.png
layout: provider
mcp_servers:
- description: Remote MCP server at propertylabs.org.
  name: PropertyLabs MCP Server
  slug: propertylabs-org-mcp-yml
modified: '2026-11-22'
name: PropertyLabs
nav: Providers
network: true
overview: 'PropertyLabs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Construction, Data Intelligence, Permit Data, and Analytics.


  PropertyLabs'' developer surface includes documentation, API reference, pricing, and 11 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 17.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.8
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PropertyLabs Domain Security
  slug: propertylabs-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: propertylabs-org
tags:
- Real Estate
- Construction
- Data Intelligence
- Permit Data
- Analytics
website: https://propertylabs.org/
---
