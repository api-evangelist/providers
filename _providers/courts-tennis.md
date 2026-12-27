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
- description: 'Read-only, unauthenticated remote MCP server (Streamable HTTP) that answers questions over the Courts.tennis directory of places to play tennis in 50 cities. Tools list_cities, find_courts, get_court '
  name: Courts.tennis MCP Server
  slug: courts-tennis-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/courts-tennis/plans/courts-tennis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/courts-tennis-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/courts-tennis/conventions/courts-tennis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/courts-tennis-conventions.yml
- group: auth
  href: https://artifacts.apis.io/courts-tennis/authentication/courts-tennis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/courts-tennis-authentication.yml
- group: design
  href: https://artifacts.apis.io/courts-tennis/lifecycle/courts-tennis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/courts-tennis-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/courts-tennis/llms/courts-tennis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/courts-tennis-llms.txt
- group: agent
  href: https://artifacts.apis.io/courts-tennis/mcp/courts-tennis-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/courts-tennis-mcp.yml
- group: other
  href: https://artifacts.apis.io/courts-tennis/hosts/courts-tennis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/courts-tennis-hosts.yml
- group: other
  href: https://artifacts.apis.io/courts-tennis/vendors/courts-tennis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/courts-tennis-vendors.yml
- group: auth
  href: https://artifacts.apis.io/courts-tennis/security/courts-tennis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/courts-tennis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.courts.tennis/
- group: docs
  title: ''
  type: Documentation
  url: https://www.courts.tennis/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://www.courts.tennis/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.courts.tennis/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.courts.tennis/privacy
- group: commercial
  href: https://artifacts.apis.io/courts-tennis/terms/courts-tennis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/courts-tennis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/courts-tennis/privacy/courts-tennis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/courts-tennis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/courts-tennis/eligibility/courts-tennis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/courts-tennis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/courts-tennis/ai-preferences/courts-tennis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/courts-tennis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/courts-tennis/data-license/courts-tennis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/courts-tennis-data-license.yml
created: '2026-11-04'
description: Courts.tennis ("Courts") is a free reference directory of places to play tennis in New York City, Melbourne, London, Paris, Toronto, Washington DC, Madrid, Miami and 42 more cities. For each venue it records whether you walk on, book or must join, how to book, what it costs, how many courts it has and their surface, and the page each fact was read on. The compilation is offered under CC BY 4.0. It is published by 4GRAND (grand.tennis, a fantasy Grand Slam tennis product) and exposes a read-only, unauthenticated remote MCP server at https://www.courts.tennis/mcp, listed in the official MCP registry as tennis.courts/nyc-tennis-courts.
image: https://www.courts.tennis/brand/courts/icon-512.png
json_schemas:
- name: Courts Tennis Find Courts Input
  property_count: 10
  slug: courts-tennis-find-courts-input
- name: Courts Tennis Get Court Input
  property_count: 2
  slug: courts-tennis-get-court-input
layout: provider
mcp_servers:
- description: Read-only, unauthenticated remote MCP server (Streamable HTTP) over the Courts.tennis directory of places to play tennis in 50 cities. Advertised in https://www.courts.tennis/llms.txt ("Ask this direc
  name: Courts.tennis MCP Server
  slug: courts-tennis-mcp-server
modified: '2026-11-04'
name: Courts.tennis
nav: Providers
network: true
overview: 'Courts.tennis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tennis, Sports, Sports Facilities, and Directories.


  Courts.tennis'' developer surface includes authentication, documentation, support, and 16 more developer resources.'
plans:
- name: Courts.tennis Plans Pricing
  plan_count: 1
  slug: courts-tennis-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Courts.tennis Rate Limits
  slug: courts-tennis-rate-limits
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 13.3
      score: 16.3
      weight: 0.15
    base: 25.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.43
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.0
    catalog_earned_first_party: 8.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 14.3
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 26.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Courts.tennis Authentication
  slug: courts-tennis-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Courts.tennis Domain Security
  slug: courts-tennis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: courts-tennis
tags:
- Company
- Tennis
- Sports
- Sports Facilities
- Directories
- Open Data
- MCP
- Travel
website: https://www.courts.tennis/
---
