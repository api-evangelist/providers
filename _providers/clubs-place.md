---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote streamable-HTTP MCP server that connects MCP-capable AI clients (Claude, ChatGPT, Perplexity) to CLUBS work memory, as configured in FRAME00's own Perplexity plugin manifest (github.com/frame00
  name: CLUBS MCP Server
  slug: clubs-mcp
- description: CLUBS daily-report (日報) submission MCP server, published in the official MCP Registry as place.clubs/nippo v1.0.1. AI agents submit work summaries as self-reports and check daily-report status (publis
  name: CLUBS Nippo MCP Server
  slug: clubs-nippo-mcp
artifact_total: 9
common:
- group: build
  href: https://artifacts.apis.io/clubs-place/integrations/clubs-place-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clubs-place-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/clubs-place/plans/clubs-place-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clubs-place-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/clubs-place/cli/clubs-place-cli.yml
  title: ''
  type: CLI
  url: cli/clubs-place-cli.yml
- group: auth
  href: https://artifacts.apis.io/clubs-place/authentication/clubs-place-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clubs-place-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clubs-place/scopes/clubs-place-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clubs-place-scopes.yml
- group: operate
  href: https://artifacts.apis.io/clubs-place/lifecycle/clubs-place-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/clubs-place-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clubs-place/lifecycle/clubs-place-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clubs-place-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clubs-place/conformance/clubs-place-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clubs-place-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clubs-place/well-known/clubs-place-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clubs-place-well-known.yml
- group: other
  href: https://artifacts.apis.io/clubs-place/hosts/clubs-place-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clubs-place-hosts.yml
- group: other
  href: https://artifacts.apis.io/clubs-place/vendors/clubs-place-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clubs-place-vendors.yml
- group: build
  href: https://artifacts.apis.io/clubs-place/packages/clubs-place-packages.yml
  title: ''
  type: SDKs
  url: packages/clubs-place-packages.yml
- group: build
  href: https://artifacts.apis.io/clubs-place/packages/clubs-place-packages.yml
  title: ''
  type: Packages
  url: packages/clubs-place-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.clubs.place/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.devprotocol.xyz/clubs/
- group: auth
  href: https://artifacts.apis.io/clubs-place/security/clubs-place-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clubs-place-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clubs.place/
- group: company
  title: ''
  type: Blog
  url: https://clubs.place/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clubs.place/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clubs.place/privacy
- group: operate
  title: ''
  type: Community
  url: https://developers.clubs.place/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/FRAME00COM
- group: commercial
  href: https://artifacts.apis.io/clubs-place/terms/clubs-place-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clubs-place-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clubs-place/privacy/clubs-place-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clubs-place-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clubs-place/eligibility/clubs-place-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clubs-place-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clubs-place/ai-preferences/clubs-place-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clubs-place-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clubs-place/data-license/clubs-place-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clubs-place-data-license.yml
created: '2026-11-04'
description: CLUBS is an AI work-memory and daily-report service from FRAME00 Inc. (フレームダブルオー株式会社, Tokyo). After working with Claude, ChatGPT or other assistants, users say "memo this to CLUBS" and decisions are kept so any AI can continue later; CLUBS connects to MCP-capable AI clients by registering its URL and approving the connection, and delivers morning daily reports and month-end work reports. FRAME00 also offers CLUBS for PUBLIC, a resident-participation platform for local governments.
image: https://clubs.place/assets/personal-lp/ogp.png?v=3
layout: provider
mcp_servers:
- description: ''
  name: CLUBS MCP Server
  slug: mcp
- description: ''
  name: CLUBS MCP Server
  slug: mcp-2
modified: '2026-11-04'
name: CLUBS
nav: Providers
network: true
overview: 'CLUBS is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, MCP, Productivity, and Notes.


  CLUBS''s developer surface includes CLI, authentication, documentation, engineering blog, and 23 more developer resources.'
plans:
- name: CLUBS Plans Pricing
  plan_count: 2
  slug: clubs-place-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: CLUBS Rate Limits
  slug: clubs-place-rate-limits
scopes:
- name: CLUBS Scopes
  scope_count: 3
  slug: clubs-place-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 30.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.05
  coverage:
    artifact_dirs: 22
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 68.3
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CLUBS Authentication
  slug: clubs-place-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CLUBS Domain Security
  slug: clubs-place-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clubs-place
tags:
- Company
- Artificial Intelligence
- MCP
- Productivity
- Notes
- Reporting
- Japan
website: https://clubs.place/
---
