---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CharityAPI Agentic Access
  operation_count: 3
  slug: charityapi-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.charityapi.org/api
  baseurl_source: declared
  description: Typeahead search across nonprofit organization names
  name: CharityAPI Autocomplete API
  slug: charityapi-autocomplete-api
- baseURL: https://api.charityapi.org/api
  baseurl_source: declared
  description: Look up US nonprofit organization records by EIN
  name: CharityAPI Organizations API
  slug: charityapi-organizations-api
- baseURL: https://api.charityapi.org/api
  baseurl_source: declared
  description: Verify whether an EIN is a tax-deductible public charity
  name: CharityAPI Public Charity Check API
  slug: charityapi-public-charity-check-api
artifact_total: 18
collections:
- collection_type: open
  name: Charity Autocomplete API
  slug: open-charityapi-autocomplete-api
- collection_type: open
  name: Charity Autocomplete Organizations API
  slug: open-charityapi-organizations-api
- collection_type: open
  name: Charity Autocomplete Public Charity Check API
  slug: open-charityapi-public-charity-check-api
- collection_type: open
  name: CharityAPI
  slug: open-charityapi
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/charityapi/overview
- group: commercial
  href: https://artifacts.apis.io/charityapi/plans/charityapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/charityapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/charityapi/rate-limits/charityapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/charityapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/charityapi/finops/charityapi-finops.yml
  title: ''
  type: FinOps
  url: finops/charityapi-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.charityapi.org/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.charityapi.org/news/feed.xml
- group: agent
  href: https://artifacts.apis.io/charityapi/agentic-access/charityapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/charityapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/charityapi/security/charityapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/charityapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/charityapi/authentication/charityapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/charityapi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.charityapi.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.charityapi.org/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.charityapi.org/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.charityapi.org/blog
- group: start
  title: ''
  type: Signup
  url: https://www.charityapi.org/get-started
- group: operate
  title: ''
  type: Support
  url: https://www.charityapi.org/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.charityapi.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.charityapi.org/privacy
- group: design
  href: https://artifacts.apis.io/charityapi/json-ld/charityapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/charityapi-context.jsonld
- group: docs
  href: https://artifacts.apis.io/charityapi/json-schema/charityapi-organization-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/charityapi-organization-schema.json
- group: docs
  href: https://artifacts.apis.io/charityapi/json-schema/charityapi-public-charity-check-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/charityapi-public-charity-check-schema.json
created: '2025-03-01'
description: CharityAPI provides a simple REST API for data about US nonprofits and charities sourced directly from IRS filings. Developers can retrieve nonprofit records by EIN, verify whether an organization is a public charity (501c3) with tax-deductible status, and integrate organization name autocomplete to power donation, vetting, and compliance workflows.
finops:
- has_sources: false
  method: generated
  name: CharityAPI Finops
  primary_unit: request
  service_category: API
  slug: charityapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/charityapi.png
json_schemas:
- name: CharityAPI Organization
  property_count: 20
  slug: charityapi-organization
- name: CharityAPI Public Charity Check
  property_count: 2
  slug: charityapi-public-charity-check
jsonld:
- class_count: 0
  name: Charityapi Context
  property_count: 2
  slug: charityapi-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.charityapi.org over HTTP.
  name: CharityAPI MCP Server
  slug: charityapi
modified: '2026-10-06'
name: CharityAPI
nav: Providers
network: true
overview: 'CharityAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Autocomplete API, Organizations API, and Public Charity Check API. Tagged areas include 501c3, Charities, Donations, EIN, and IRS.


  The CharityAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CharityAPI''s developer surface includes engineering blog, authentication, documentation, pricing, signup flow, support, and 14 more developer resources.'
plans:
- name: CharityAPI Plans Pricing
  plan_count: 3
  slug: charityapi-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: CharityAPI Rate Limits
  slug: charityapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CharityAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: charityapi-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 35.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.32
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 61.7
    developer_ergonomics: 40.7
    discoverability: 68.3
    operational_transparency: 7.1
  previous_composite: 35.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/charityapi/charityapi-2026-06-20T174221.png
security:
- kind: authentication
  name: CharityAPI Authentication
  slug: charityapi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CharityAPI Domain Security
  slug: charityapi-domain-security
  summary_line: TLSv1.3 · HSTS
slug: charityapi
tags:
- 501c3
- Charities
- Donations
- EIN
- IRS
- Non-Profit
- Tax Compliance
- Verification
website: https://www.charityapi.org/
---
