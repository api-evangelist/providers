---
access_model:
  confidence: medium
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
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Vincario Agentic Access
  operation_count: 16
  slug: vincario-agentic-access
  summary_line: 16 operations
api_count: 1
apis:
- baseURL: https://api.vincario.com/3.2
  baseurl_source: declared
  description: Decode a VIN into a vehicle specification (VIN Decode) and list which fields can be decoded for a VIN (VIN Decode Info).
  name: Vincario VIN Decoder API
  slug: vincario-vin-decoder-api
- baseURL: https://api.vincario.com/3.2
  baseurl_source: declared
  description: Look up manufacturer (OEM) data for a VIN.
  name: Vincario OEM VIN Lookup API
  slug: vincario-oem-vin-lookup-api
- baseURL: https://api.vincario.com/3.2
  baseurl_source: declared
  description: Retrieve manufacturer (OEM) service history for a VIN.
  name: Vincario OEM Service History API
  slug: vincario-oem-service-history-api
- baseURL: https://api.vincario.com/3.2
  baseurl_source: declared
  description: Estimate the market value of a vehicle by VIN.
  name: Vincario Vehicle Market Value API
  slug: vincario-vehicle-market-value-api
- baseURL: https://api.vincario.com/3.2
  baseurl_source: declared
  description: Check whether a VIN appears in supported stolen-vehicle databases.
  name: Vincario Stolen Check API
  slug: vincario-stolen-check-api
- baseURL: https://api.vincario.com/3.2
  baseurl_source: declared
  description: Return the remaining credit balance of the account.
  name: Vincario Credit Balance API
  slug: vincario-get-balance-api
- baseURL: https://api.vincario.com/3.2
  baseurl_source: declared
  description: Value lists for vehicle makes, models, make and model combinations, body, color, drive, fuel, product type and transmission.
  name: Vincario Enums API
  slug: vincario-enums-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/vincario/agentic-access/vincario-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vincario-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vincario/security/vincario-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vincario-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vincario/security/vincario-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vincario-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vincario/authentication/vincario-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vincario-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vincario
- group: company
  title: ''
  type: Website
  url: https://vincario.com
- group: docs
  title: ''
  type: Documentation
  url: https://vincario.com/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://vincario.com/api-docs/3.2/
- group: docs
  title: Vincario API 3.2 OpenAPI (provider-published, saved verbatim in openapi/_original/vincario-openapi.yml)
  type: OpenAPI
  url: https://vincario.com/api-docs/openapi/3.2
- group: agent
  href: https://artifacts.apis.io/vincario/mcp/vincario-mcp.yml
  title: Vincario MCP server (com.vincario/vehicle-data, https://mcp.vincario.com/mcp)
  type: MCPServer
  url: mcp/vincario-mcp.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Vincario/MCP-vincario
- group: other
  title: VIN OCR Scanner (API exists; public API documentation not yet published)
  type: Features
  url: https://vincario.com/vin-ocr-scanner/
- group: other
  title: License Plate Lookup (UK registration plates)
  type: Features
  url: https://vincario.com/license-plate-lookup/
- group: commercial
  href: https://artifacts.apis.io/vincario/plans/vincario-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vincario-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vincario/rate-limits/vincario-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vincario-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vincario/finops/vincario-finops.yml
  title: ''
  type: FinOps
  url: finops/vincario-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://vincario.com/blog/feed/
created: '2026-06-21'
description: Vincario (vincario.com, formerly vindecoder.eu) provides a REST API, currently version 3.2, that decodes a Vehicle Identification Number (VIN) into a vehicle specification and provides OEM VIN lookup, OEM service history, vehicle market value, stolen-vehicle checks, value lists (enums) for makes, models and other attributes, and the account credit balance. Requests are authenticated with an API key plus a control sum in the URL path. Vincario also runs a public MCP server (com.vincario/vehicle-data) and offers VIN OCR scanning and UK license plate lookup services, whose APIs are not yet publicly documented.
finops:
- has_sources: true
  method: generated
  name: Vincario Finops
  primary_unit: ''
  service_category: Data and Analytics
  slug: vincario-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vincario.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.vincario.com over streamable HTTP; 4 tools listed.
  name: Vincario MCP server (com.vincario/vehicle-data, https://mcp.vincario.com/mcp)
  slug: com-vincario-vehicle-data
modified: '2026-10-06'
name: Vincario
nav: Providers
network: true
overview: 'Vincario publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including VIN Decoder API, OEM VIN Lookup API, OEM Service History API, and 4 more. Tagged areas include VIN, Vehicle Data, Automotive, VIN Decoding, and Market Value.


  The Vincario catalog on APIs.io includes 1 Spectral governance ruleset.


  Vincario''s developer surface includes authentication, documentation, API reference, engineering blog, and 13 more developer resources.'
plans:
- name: Vincario Plans Pricing
  plan_count: 5
  slug: vincario-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Vincario Rate Limits
  slug: vincario-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Vincario API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: vincario-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 33.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.45
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.5
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/vincario/vincario-2026-09-02T165927.png
security:
- kind: authentication
  name: Vincario Authentication
  slug: vincario-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Vincario Domain Security
  slug: vincario-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Vincario Vulnerability Disclosure
  slug: vincario-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vincario
tags:
- VIN
- Vehicle Data
- Automotive
- VIN Decoding
- Market Value
website: https://vincario.com
---
