---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sex Offenders API Agentic Access
  operation_count: 2
  slug: sex-offenders-api-agentic-access
  summary_line: 2 operations
api_count: 2
apis:
- description: Sex Offenders API Definition. The Sex Offenders API lets you request registered sex offenders across the US by name or zip code (Disclaimer).
  name: Sex Offenders API
  slug: sex-offenders-api
- baseURL: https://api.crimeometer.com/v5
  baseurl_source: declared
  description: The CrimeoMeter Sex Offenders API — 2 published operations (record search and radius search) over US state sex offender registry data, transcribed from CrimeoMeter's public Postman collection.
  name: Sex Offenders API Sex Offenders API
  slug: sex-offenders-api-sex-offenders-api
artifact_total: 14
collections:
- collection_type: open
  name: Crimeometer Sex Offenders API
  slug: open-sex-offenders-api-sex-offenders-api
- collection_type: open
  name: Crimeometer Sex Offenders API
  slug: open-sex-offenders-api
common:
- group: other
  href: https://artifacts.apis.io/sex-offenders-api/capabilities/sex-offenders-api-capability-edges.yml
  title: Sex Offenders API Business Capability Map
  type: CapabilityMap
  url: capabilities/sex-offenders-api-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/sex-offenders-api/finops/sex-offenders-api-finops.yml
  title: ''
  type: FinOps
  url: finops/sex-offenders-api-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.crimeometer.com/
- group: agent
  href: https://artifacts.apis.io/sex-offenders-api/agentic-access/sex-offenders-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sex-offenders-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sex-offenders-api/security/sex-offenders-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sex-offenders-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sex-offenders-api/authentication/sex-offenders-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sex-offenders-api-authentication.yml
- group: build
  href: https://artifacts.apis.io/sex-offenders-api/packages/sex-offenders-api-packages.yml
  title: ''
  type: Packages
  url: packages/sex-offenders-api-packages.yml
- group: agent
  href: https://artifacts.apis.io/sex-offenders-api/mcp/sex-offenders-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sex-offenders-api-mcp.yml
- group: build
  href: https://artifacts.apis.io/sex-offenders-api/mcp/sex-offenders-api-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sex-offenders-api-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sex-offenders-api/llms/sex-offenders-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sex-offenders-api-llms.txt
- group: design
  href: https://artifacts.apis.io/sex-offenders-api/conformance/sex-offenders-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sex-offenders-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/sex-offenders-api/errors/sex-offenders-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sex-offenders-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sex-offenders-api/lifecycle/sex-offenders-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sex-offenders-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sex-offenders-api/conventions/sex-offenders-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sex-offenders-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/sex-offenders-api/data-model/sex-offenders-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sex-offenders-api-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/sex-offenders-api/plans/sex-offenders-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sex-offenders-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sex-offenders-api/rate-limits/sex-offenders-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sex-offenders-api-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/sex-offenders-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/12755833/TzK2auPn
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.crimeometer.com/products
- group: docs
  title: ''
  type: Documentation
  url: https://www.crimeometer.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://documenter.getpostman.com/view/12755833/TzK2auPn
- group: commercial
  title: ''
  type: Pricing
  url: https://www.crimeometer.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.crimeometer.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.crimeometer.com/blog-feed.xml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crimeometer.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crimeometer.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.crimeometer.com/#contactus
- group: start
  title: ''
  type: SignUp
  url: https://www.crimeometer.com/#contactus
- group: commercial
  href: https://artifacts.apis.io/sex-offenders-api/terms/sex-offenders-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sex-offenders-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sex-offenders-api/privacy/sex-offenders-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sex-offenders-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sex-offenders-api/eligibility/sex-offenders-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sex-offenders-api-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sex-offenders-api/data-license/sex-offenders-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sex-offenders-api-data-license.yml
created: '2024-11-13'
description: The Sex Offenders API from CrimeoMeter (CityCop Corporation dba CrimeoMeter, San Francisco) returns registered sex offender records from US state registries, searchable by zip code, first/last name, alias, birthdate, a last-updated window, or a latitude/longitude radius. Records carry identity, physical description, charges, registry status (predator, absconder) and geocoded address, plus created/last-updated/last-synced timestamps that expose how fresh each record is against its source registry. Access is a private x-api-key issued by hand through the Contact Us form; there is no self-service signup. CrimeoMeter publishes no OpenAPI, but does publish a public Postman collection covering v5 of this API.
finops:
- has_sources: true
  method: derived
  name: Sex Offenders API Finops
  primary_unit: ''
  service_category: ''
  slug: sex-offenders-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sex-offenders-api.png
layout: provider
mcp_servers:
- description: 'CrimeoMeter serves a live, anonymous, remote MCP endpoint from its own domain. IMPORTANT SCOPE NOTE: this is the Wix Site MCP that the Wix platform provisions for every site it hosts (crimeometer.com '
  name: CrimeoMeter Site MCP
  slug: crimeometer-site-mcp
modified: '2026-08-28'
name: Sex Offenders API
nav: Providers
network: true
overview: 'Sex Offenders API publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network, including Sex Offenders API, and 1 more. Tagged areas include Sex Offenders, Public Safety, Crime, Background Checks, and Criminal Justice.


  The Sex Offenders API catalog on APIs.io includes 1 Spectral governance ruleset.


  Sex Offenders API''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, support, signup flow, and 26 more developer resources.'
plans:
- name: Sex Offenders API Plans Pricing
  plan_count: 2
  slug: sex-offenders-api-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Sex Offenders API Rate Limits
  slug: sex-offenders-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Sex Offenders API API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: sex-offenders-api-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    base: 46.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.61
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 60.6
    contract_governance: 18.2
    contract_quality: 60.7
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/sex-offenders-api/sex-offenders-api-2026-06-20T193740.png
security:
- kind: authentication
  name: Sex Offenders API Authentication
  slug: sex-offenders-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sex Offenders API Domain Security
  slug: sex-offenders-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: search-sex-offender-registry-by-name
  slug: sex-offenders-api-search-registry-by-name
  url: https://artifacts.apis.io/sex-offenders-api/skills/sex-offenders-api-search-registry-by-name.md
- name: search-sex-offender-registry-near-a-location
  slug: sex-offenders-api-search-registry-near-a-location
  url: https://artifacts.apis.io/sex-offenders-api/skills/sex-offenders-api-search-registry-near-a-location.md
slug: sex-offenders-api
tags:
- Sex Offenders
- Public Safety
- Crime
- Background Checks
- Criminal Justice
- Government Data
- Geospatial
- Real Estate
- Risk Management
- People Data
website: https://www.crimeometer.com/
---
