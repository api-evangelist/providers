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
    auth_clarity: bearer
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
  score: 9.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public Model Context Protocol server (Streamable HTTP, stateless JSON-RPC 2.0) for AI agents to search hotel stays, get property detail and price rooms with all-in totals and booking URLs; tools capab
  name: Callstay MCP Server
  slug: callstay-mcp-server
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/callstay-com/conventions/callstay-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/callstay-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/callstay-com/authentication/callstay-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/callstay-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/callstay-com/lifecycle/callstay-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/callstay-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/callstay-com/llms/callstay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/callstay-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/callstay-com/mcp/callstay-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/callstay-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/callstay-com/hosts/callstay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/callstay-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/callstay-com/vendors/callstay-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/callstay-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/callstay-com/security/callstay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callstay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://callstay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://callstay.com/guides
- group: operate
  title: ''
  type: Support
  url: https://callstay.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://callstay.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://callstay.com/privacy
- group: commercial
  href: https://artifacts.apis.io/callstay-com/terms/callstay-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/callstay-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/callstay-com/privacy/callstay-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/callstay-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/callstay-com/eligibility/callstay-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/callstay-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/callstay-com/ai-preferences/callstay-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/callstay-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/callstay-com/data-license/callstay-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/callstay-com-data-license.yml
created: '2026-11-03'
description: 'Callstay is a hotel reservation service, operated by Spotbo, Inc. (Delaware, US), that books hotel rooms online or by phone: a guest describes the stay in plain language and Callstay finds the room, arranges details with the property and completes the booking on the guest''s behalf. It targets group room blocks, extended weekly or monthly stays, constrained requests (adjoining rooms, accessibility, pets, parking) and company-invoiced bookings, and publishes a public Model Context Protocol server at https://callstay.com/api/mcp for AI agents to search stays, get properties and price rooms.'
image: https://callstay.com/opengraph-image
json_schemas:
- name: capabilities input
  property_count: 0
  slug: callstay-com-mcp-capabilities-input
- name: get_property input
  property_count: 1
  slug: callstay-com-mcp-get-property-input
- name: price_stay input
  property_count: 7
  slug: callstay-com-mcp-price-stay-input
- name: search_stays input
  property_count: 9
  slug: callstay-com-mcp-search-stays-input
- name: Callstay Com Mcp Tools List
  property_count: 0
  slug: callstay-com-mcp-tools-list
layout: provider
mcp_servers:
- description: 'Public Model Context Protocol server operated by Callstay (Spotbo, Inc.) for AI agents to search hotel stays, get property detail and price rooms with all-in totals and booking URLs. Search, property '
  name: Callstay MCP Server
  slug: callstay-mcp-server
modified: '2026-11-03'
name: Callstay
nav: Providers
network: true
overview: 'Callstay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Hotels, Hotel Booking, and Accommodation.


  Callstay''s developer surface includes authentication, documentation, support, and 15 more developer resources.'
plans:
- name: Callstay Plans Pricing
  plan_count: 0
  slug: callstay-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Callstay Rate Limits
  slug: callstay-com-rate-limits
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 22.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.43
  coverage:
    artifact_dirs: 21
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 14.3
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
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
screenshot: https://apis.io/screenshots/callstay-com/callstay-com-2026-12-08T195225.png
security:
- kind: authentication
  name: Callstay Authentication
  slug: callstay-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Callstay Domain Security
  slug: callstay-com-domain-security
  summary_line: TLSv1.3
slug: callstay-com
tags:
- Company
- Travel
- Hotels
- Hotel Booking
- Accommodation
- Reservations
- MCP
- AI Agents
website: https://callstay.com/
---
