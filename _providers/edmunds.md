---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - finops
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Edmunds Agentic Access
  operation_count: 7
  slug: edmunds-agentic-access
  summary_line: 7 operations
api_count: 2
apis:
- description: The Edmunds Dealership API is a tool that provides real-time access to data on cars for sale at dealerships across the country. By connecting to the API, users can search for specific makes and models
  name: Edmunds Dealership API
  slug: edmunds-dealership-api
- description: 'Edmunds API is a robust software interface that provides access to a vast database of automotive information and data. With this API, users can access details on car specifications, pricing, reviews, '
  name: Edmunds API
  slug: edmunds
- baseURL: https://api.edmunds.com
  baseurl_source: declared
  description: The Vehicle API from Edmunds — 5 operation(s) for vehicle.
  name: Edmunds Vehicle API
  slug: edmunds-vehicle-api
- baseURL: https://api.edmunds.com
  baseurl_source: declared
  description: The Aiplugin API from Edmunds — 2 operation(s) for aiplugin.
  name: Edmunds Aiplugin API
  slug: edmunds-aiplugin-api
artifact_total: 20
collections:
- collection_type: open
  name: Edmunds Vehicle API
  slug: open-edmunds-vehicle-api
- collection_type: open
  name: Edmunds Vehicle API
  slug: open-edmunds
common:
- group: design
  href: https://artifacts.apis.io/edmunds/rules/edmunds-rules.yml
  title: ''
  type: Spectral
  url: rules/edmunds-rules.yml
- group: design
  href: https://artifacts.apis.io/edmunds/json-ld/edmunds-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/edmunds-context.jsonld
- group: design
  href: https://artifacts.apis.io/edmunds/vocabulary/edmunds-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/edmunds-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/edmunds/hosts/edmunds-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edmunds-hosts.yml
- group: other
  href: https://artifacts.apis.io/edmunds/vendors/edmunds-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edmunds-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/edmunds/plans/edmunds-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/edmunds-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/edmunds/rate-limits/edmunds-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/edmunds-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/edmunds/finops/edmunds-finops.yml
  title: ''
  type: FinOps
  url: finops/edmunds-finops.yml
- group: other
  href: https://artifacts.apis.io/edmunds/overlays/edmunds-cars-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/edmunds-cars-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/edmunds/mcp/edmunds-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/edmunds-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.edmunds.com/
- group: agent
  href: https://artifacts.apis.io/edmunds/agentic-access/edmunds-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/edmunds-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/edmunds/security/edmunds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edmunds-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/edmunds/authentication/edmunds-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edmunds-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/edmunds
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/edmunds-com
- group: start
  title: Edmunds Developer Network
  type: Portal
  url: https://developer.edmunds.com/
- group: commercial
  title: The Edmunds API Terms of Service
  type: TermsOfService
  url: https://developer.edmunds.com/terms_of_service.html
- group: docs
  title: API Branding Guide
  type: Documentation
  url: https://developer.edmunds.com/api_branding_guide.html
- group: operate
  title: Edmunds Developer FAQ
  type: FAQ
  url: https://developer.edmunds.com/faq.html
- group: operate
  title: Contact Us | Edmunds Developer Portal
  type: Contact
  url: https://developer.edmunds.com/contact_us.html
- group: build
  title: SDKs and Code Samples
  type: SDKs
  url: https://developer.edmunds.com/api-documentation/overview/#sec-9
- group: build
  href: https://artifacts.apis.io/edmunds/packages/edmunds-packages.yml
  title: ''
  type: Packages
  url: packages/edmunds-packages.yml
- group: build
  href: https://artifacts.apis.io/edmunds/packages/edmunds-packages.yml
  title: Edmunds first-party client libraries
  type: SDKs
  url: packages/edmunds-packages.yml
- group: agent
  href: https://artifacts.apis.io/edmunds/well-known/edmunds-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edmunds-well-known.yml
- group: build
  href: https://artifacts.apis.io/edmunds/well-known/edmunds-ai-plugin.json
  title: Edmunds Cars plugin manifest
  type: OpenAIPluginManifest
  url: well-known/edmunds-ai-plugin.json
- group: design
  href: https://artifacts.apis.io/edmunds/conventions/edmunds-conventions.yml
  title: ''
  type: Conventions
  url: conventions/edmunds-conventions.yml
- group: design
  href: https://artifacts.apis.io/edmunds/conformance/edmunds-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edmunds-conformance.yml
- group: design
  href: https://artifacts.apis.io/edmunds/lifecycle/edmunds-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/edmunds-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/edmunds/lifecycle/edmunds-lifecycle.yml
  title: Edmunds open API program retirement notice
  type: Deprecation
  url: lifecycle/edmunds-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/edmunds/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: The Edmunds Tech Blog
  type: Blog
  url: https://technology.edmunds.com/
- group: docs
  title: Api documentation
  type: APIReference
  url: https://developer.edmunds.com/api-documentation/overview/
- group: operate
  title: Contact Us | Edmunds Developer Portal
  type: Support
  url: https://developer.edmunds.com/contact_us.html
- group: docs
  title: Special Requirements | Edmunds Developer Portal
  type: Documentation
  url: https://developer.edmunds.com/special_requirements.html
- group: commercial
  href: https://artifacts.apis.io/edmunds/terms/edmunds-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/edmunds-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/edmunds/eligibility/edmunds-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/edmunds-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/edmunds/data-license/edmunds-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/edmunds-data-license.yml
coverage:
  checked: '2026-12-02'
  detail: Edmunds documents its Dealer, True Market Value and inventory endpoints only as HTML api-description pages on developer.edmunds.com (URL lines with no HTTP method), while the only published contract, api.edmunds.com/openapi.yaml, covers two aiplugin operations.
  evidence:
  - status: 200
    url: https://api.edmunds.com/openapi.yaml
  - status: 200
    url: https://developer.edmunds.com/api-documentation/dealer/details_and_location/v5/
  - status: 200
    url: https://developer.edmunds.com/api-documentation/vehicle/price_tmv/v1/
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-07-11T00:00:00.000Z'
description: Edmunds is a leading automotive data and technology platform that offers comprehensive vehicle information, expert reviews, pricing guides, and tools for consumers and partners. Through its developer portal, Edmunds provides APIs that deliver detailed specifications, editorial content, true market value (TMV), and total cost of ownership (TCO) data for millions of vehicles. The platform supports dealership integrations, market analysis, and consumer applications, emphasizing accurate, up-to-date automotive data and a partner‑focused API program.
finops:
- has_sources: false
  method: generated
  name: Edmunds Finops
  primary_unit: request
  service_category: API
  slug: edmunds-finops
  template: true
image: https://kinlane-productions2.s3.amazonaws.com/apis-json-icons/edmunds-developer-network-welcome-to-the-edmunds-api-edmunds-developer-portal.png
json_schemas:
- name: findInventoryResponse
  property_count: 1
  slug: edmunds-find-inventory-response
- name: getExpertReviewResponse
  property_count: 7
  slug: edmunds-get-expert-review-response
jsonld:
- class_count: 2
  name: Edmunds Context
  property_count: 8
  slug: edmunds-context
layout: provider
mcp_servers:
- description: MCP server; 2 tools listed. A candidate, not confirmed as published by the provider.
  name: Edmunds MCP Server
  slug: edmunds-mcp-yml
modified: '2026-09-06'
name: Edmunds
nav: Providers
network: true
overview: 'Edmunds publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Vehicle API, Aiplugin API, and 2 more. Tagged areas include Automobiles, Cars, Vehicles, Vehicle Data, and Dealership.


  The Edmunds catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Edmunds'' developer surface includes authentication, developer portal, documentation, FAQ, engineering blog, API reference, support, and 31 more developer resources.'
plans:
- name: Edmunds Plans Pricing
  plan_count: 0
  slug: edmunds-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Edmunds Rate Limits
  slug: edmunds-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Edmunds API Rules
  rule_count: 51
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 1
  slug: edmunds-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 34.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.29
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 34.6
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/edmunds/edmunds-2026-06-20T180456.png
security:
- kind: authentication
  name: Edmunds Authentication
  slug: edmunds-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Edmunds Domain Security
  slug: edmunds-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: edmunds-find-local-inventory
  slug: edmunds-find-local-inventory
  url: https://artifacts.apis.io/edmunds/skills/edmunds-find-local-inventory.md
- name: get-expert-review
  slug: edmunds-get_expert_review
  url: https://artifacts.apis.io/edmunds/skills/edmunds-get_expert_review.md
- name: edmunds-vehicle-expert-review
  slug: edmunds-vehicle-expert-review
  url: https://artifacts.apis.io/edmunds/skills/edmunds-vehicle-expert-review.md
slug: edmunds
tags:
- Automobiles
- Cars
- Vehicles
- Vehicle Data
- Dealership
- Reviews
- Pricing
- Automotive
website: https://www.edmunds.com/
---
