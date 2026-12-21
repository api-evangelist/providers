---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-20'
api_count: 2
apis:
- description: 'Read-only machine-readable JSON feed of the full SportsAPIs.dev directory: each reviewed sports odds or data API with its category, pricing scale, feature matrix (free tier, pregame and live odds, boo'
  name: SportsAPIs.dev Directory JSON
  slug: sports-api-directory
- description: 'Free, unauthenticated remote MCP server (streamable HTTP, registry name dev.sportsapis/sportsapis) with tools to find sports odds and data APIs by sport, needs, budget and region, compare two to four '
  name: SportsAPIs.dev MCP Server
  slug: sportsapis-mcp
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/sportsapis-dev/capabilities/sportsapis-dev-capability-edges.yml
  title: SportsAPIs.dev Business Capability Map
  type: CapabilityMap
  url: capabilities/sportsapis-dev-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/sportsapis-dev/conventions/sportsapis-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sportsapis-dev-conventions.yml
- group: build
  href: https://artifacts.apis.io/sportsapis-dev/mcp/sportsapis-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sportsapis-dev-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/sportsapis-dev/integrations/sportsapis-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sportsapis-dev-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/sportsapis-dev/authentication/sportsapis-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sportsapis-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/sportsapis-dev/conformance/sportsapis-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sportsapis-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sportsapis-dev/llms/sportsapis-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sportsapis-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/sportsapis-dev/hosts/sportsapis-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sportsapis-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/sportsapis-dev/vendors/sportsapis-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sportsapis-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sportsapis.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sportsapis.dev/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://sportsapis.dev/sports-mcp-servers#sportsapis-mcp
- group: auth
  href: https://artifacts.apis.io/sportsapis-dev/security/sportsapis-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sportsapis-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sportsapis.dev
- group: commercial
  href: https://artifacts.apis.io/sportsapis-dev/terms/sportsapis-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sportsapis-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sportsapis-dev/privacy/sportsapis-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sportsapis-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sportsapis-dev/eligibility/sportsapis-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sportsapis-dev-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sportsapis-dev/data-license/sportsapis-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sportsapis-dev-data-license.yml
- group: docs
  title: ''
  type: Documentation
  url: https://sportsapis.dev/sports-mcp-servers
created: '2026-10-17'
description: SportsAPIs.dev is a hand-curated directory and review site for sports odds and sports data APIs. Each listed provider has a written review at sportsapis.dev/apis/<name> comparing free tiers, pregame and live odds, bookmaker coverage, closing lines, player props, stats and pricing, aimed at developers building betting apps, odds comparison tools and sports analytics. The full directory is published as machine-readable JSON at sportsapis.dev/directory.json, and a free, unauthenticated remote MCP server (registry name dev.sportsapis/sportsapis) lets agents find, compare and look up the reviewed APIs.
image: https://sportsapis.dev/assets/images/og/og-index.webp
json_schemas:
- name: GetV1DataFilenameResponse
  property_count: 4
  slug: sportsapis-dev-get-v1-data-filename-response
- name: PostBetbuilderPriceRequest
  property_count: 1
  slug: sportsapis-dev-post-betbuilder-price-request
- name: PostBetbuilderPriceResponse
  property_count: 1
  slug: sportsapis-dev-post-betbuilder-price-response
- name: PostV1SportsSportEventsIdSgpRequest
  property_count: 1
  slug: sportsapis-dev-post-v1-sports-sport-events-id-sgp-request
jsonld:
- class_count: 4
  name: Sportsapis Dev Context
  property_count: 7
  slug: sportsapis-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at sportsapis.dev; 3 tools listed.
  name: SportsAPIs.dev MCP Server
  slug: sportsapis-dev-mcp-server
modified: '2026-12-06'
name: SportsAPIs.dev
nav: Providers
network: true
overview: 'SportsAPIs.dev is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Odds, Data, and Gambling.


  The SportsAPIs.dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SportsAPIs.dev''s developer surface includes authentication, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: SportsAPIs.dev Plans Pricing
  plan_count: 0
  slug: sportsapis-dev-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: SportsAPIs.dev Rate Limits
  slug: sportsapis-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: SportsAPIs.dev API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 4
  slug: sportsapis-dev-rules
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 24.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.34
  coverage:
    artifact_dirs: 28
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 9.9
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 25.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sportsapis-dev/sportsapis-dev-2026-11-03T143647.png
security:
- kind: authentication
  name: SportsAPIs.dev Authentication
  slug: sportsapis-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SportsAPIs.dev Domain Security
  slug: sportsapis-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sportsapis-dev
tags:
- Company
- Sports
- Odds
- Data
- Gambling
- Directory
- MCP
website: https://sportsapis.dev
---
