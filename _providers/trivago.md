---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public Model Context Protocol connector (search_hotels) plus an invite-only direct hotel-search API delivering live prices ranked by value, enriched property data, and destination price trends across '
  name: trivago Hotel Search (MCP + direct API)
  slug: trivago-hotel-search-mcp-direct-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/trivago/mcp/trivago-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/trivago-hosted-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.trivago.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.trivago.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.trivago.com/fastconnect/fast-connect-overview.html
- group: docs
  title: ''
  type: APIReference
  url: https://developer.trivago.com/fastconnect/api-updates.html
- group: start
  title: ''
  type: GettingStarted
  url: https://company.trivago.com/get-listed/
- group: start
  title: ''
  type: SignUp
  url: https://company.trivago.com/get-listed/booking-sites-contact
- group: operate
  title: ''
  type: Support
  url: https://support.trivago.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://businessblog.trivago.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trivago
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trivago.com/en-US/sp/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.trivago.com/en-US/sp/privacy-policy
- group: agent
  href: https://artifacts.apis.io/trivago/mcp/trivago-mcp.yml
  title: trivago hosted MCP server
  type: MCPServer
  url: mcp/trivago-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trivago/llms/trivago-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trivago-llms.txt
- group: agent
  href: https://artifacts.apis.io/trivago/well-known/trivago-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trivago-well-known.yml
- group: auth
  href: https://artifacts.apis.io/trivago/well-known/trivago-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trivago-security.txt
- group: design
  href: https://artifacts.apis.io/trivago/conformance/trivago-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trivago-conformance.yml
- group: auth
  href: https://artifacts.apis.io/trivago/security/trivago-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trivago-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trivago/security/trivago-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trivago-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.trivago.com/cyber-security
- group: other
  href: https://artifacts.apis.io/trivago/privacy/trivago-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trivago-privacy-policy.yml
created: '2026-07-17'
description: 'trivago (trivago N.V.) is a global hotel and accommodation metasearch engine, founded in Düsseldorf, Germany in 2005, that aggregates prices, ratings, and reviews from 250+ booking sites across more than 7 million properties in 190 countries and 31 languages. trivago does not hold inventory — its role is to surface the full competitive market and connect travelers to the best available deal, including member, loyalty, and direct-hotel rates that individual booking platforms do not show by default. For programmatic access, trivago is AI-native: it publishes a public, no-auth Model Context Protocol (MCP) connector exposing a search_hotels tool, an invite-only direct hotel-search API, and a partner Connectivity Suite (FastConnect for real-time rates and availability, plus a Conversion Tracking API). It also operates trivago Hotel Manager (Business Studio) for hoteliers.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trivago.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.trivago.com over HTTP; 1 tool listed.
  name: Trivago MCP Server
  slug: trivago
modified: '2026-07-21'
name: Trivago
nav: Providers
network: true
overview: 'Trivago is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Hotels, Accommodation, and Metasearch.


  Trivago''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, and 15 more developer resources.'
random_paper: 4
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 25.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 27.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trivago/trivago-2026-09-02T164304.png
security:
- kind: domain-security
  name: Trivago Domain Security
  slug: trivago-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Trivago Vulnerability Disclosure
  slug: trivago-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: trivago
tags:
- Company
- Travel
- Hotels
- Accommodation
- Metasearch
- Hotel Search
- Price Comparison
- Booking
- Hospitality
- MCP
- AI Agents
website: https://www.trivago.com/
---
