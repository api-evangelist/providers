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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Mlsgrid Agentic Access
  operation_count: 8
  slug: mlsgrid-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://api.mlsgrid.com/v2/
  baseurl_source: declared
  description: Enumerated lookup values per originating MLS.
  name: mlsgrid Lookup API
  phrasing_intents:
  - id: listLookups
    intent: List lookup values for an MLS system
    question: What enumerated values does a particular MLS use for a field like property type?
  phrasing_ops: 1
  slug: mlsgrid-lookup-api
- baseURL: https://api.mlsgrid.com/v2/
  baseurl_source: declared
  description: Listing media (photos, virtual tours) expanded from Property.
  name: mlsgrid Media API
  phrasing_intents:
  - id: listMedia
    intent: List media records
    question: How do I replicate media records from an MLS?
  phrasing_ops: 1
  slug: mlsgrid-media-api
- baseURL: https://api.mlsgrid.com/v2/
  baseurl_source: declared
  description: Real estate agents (RESO Data Dictionary Member resource).
  name: mlsgrid Member API
  phrasing_intents:
  - id: listMembers
    intent: List member (agent) records
    question: How do I pull agent records from the MLS Grid member feed?
  phrasing_ops: 1
  slug: mlsgrid-member-api
- baseURL: https://api.mlsgrid.com/v2/
  baseurl_source: declared
  description: OData service and EDMX metadata.
  name: mlsgrid Metadata API
  phrasing_intents:
  - id: getMetadata
    intent: Get the API metadata document
    question: What entity types and properties does the MLS Grid API expose?
  phrasing_ops: 1
  slug: mlsgrid-metadata-api
- baseURL: https://api.mlsgrid.com/v2/
  baseurl_source: declared
  description: Brokerage offices (RESO Data Dictionary Office resource).
  name: mlsgrid Office API
  phrasing_intents:
  - id: listOffices
    intent: List brokerage offices
    question: How do I get the brokerage offices from an originating system?
  phrasing_ops: 1
  slug: mlsgrid-office-api
- baseURL: https://api.mlsgrid.com/v2/
  baseurl_source: declared
  description: Open house events (RESO Data Dictionary OpenHouse resource).
  name: mlsgrid OpenHouse API
  phrasing_intents:
  - id: listOpenHouses
    intent: List open house events
    question: How do I pull open house events from the MLS Grid?
  phrasing_ops: 1
  slug: mlsgrid-openhouse-api
- baseURL: https://api.mlsgrid.com/v2/
  baseurl_source: declared
  description: Property listings (RESO Data Dictionary Property resource).
  name: mlsgrid Property API
  phrasing_intents:
  - id: listProperties
    intent: Replicate property listings from an MLS
    question: How do I pull property listings from an MLS board into my app?
  - id: getProperty
    intent: Get a single property record
    question: How do I look up one property by its listing key?
  phrasing_ops: 2
  slug: mlsgrid-property-api
artifact_total: 45
collections:
- collection_type: open
  name: MLS Grid RESO Web Lookup API
  slug: open-mlsgrid-lookup-api
- collection_type: open
  name: MLS Grid RESO Web Lookup Media API
  slug: open-mlsgrid-media-api
- collection_type: open
  name: MLS Grid RESO Web Lookup Member API
  slug: open-mlsgrid-member-api
- collection_type: open
  name: MLS Grid RESO Web Lookup Metadata API
  slug: open-mlsgrid-metadata-api
- collection_type: open
  name: MLS Grid RESO Web Lookup Office API
  slug: open-mlsgrid-office-api
- collection_type: open
  name: MLS Grid RESO Web Lookup OpenHouse API
  slug: open-mlsgrid-openhouse-api
- collection_type: open
  name: MLS Grid RESO Web Lookup Property API
  slug: open-mlsgrid-property-api
- collection_type: open
  name: MLS Grid RESO Web API
  slug: open-mlsgrid-reso-web-api
common:
- group: other
  href: https://artifacts.apis.io/mlsgrid/capabilities/mlsgrid-capability-edges.yml
  title: Mlsgrid Business Capability Map
  type: CapabilityMap
  url: capabilities/mlsgrid-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mlsgrid.com/interest-form
- group: company
  title: ''
  type: Website
  url: https://www.mlsgrid.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.mlsgrid.com/interest-form
- group: commercial
  title: ''
  type: LicenseAgreement
  url: https://www.mlsgrid.com/s/MLS-GRID-Data-License-Agreement.pdf
- group: operate
  title: ''
  type: FAQ
  url: https://www.mlsgrid.com/faq
- group: other
  title: ''
  type: Overview
  url: https://www.mlsgrid.com/overview
- group: company
  title: ''
  type: About
  url: https://www.mlsgrid.com/whoisthemlsgrid
- group: other
  title: ''
  type: Customers
  url: https://www.mlsgrid.com/vendors
- group: company
  title: ''
  type: Blog
  url: https://www.mlsgrid.com/news
- group: auth
  title: ''
  type: Certification
  url: https://certification.reso.org/summary/T00000045
- group: auth
  title: ''
  type: Certification
  url: https://www.reso.org/certificates/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mlsgrid.com/
- group: operate
  href: https://artifacts.apis.io/mlsgrid/changelog/mlsgrid-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mlsgrid-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://certification.reso.org/summary/T00000045
- group: design
  href: https://artifacts.apis.io/mlsgrid/conformance/mlsgrid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mlsgrid-conformance.yml
- group: design
  href: https://artifacts.apis.io/mlsgrid/conventions/mlsgrid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mlsgrid-conventions.yml
- group: design
  href: https://artifacts.apis.io/mlsgrid/errors/mlsgrid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mlsgrid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mlsgrid/lifecycle/mlsgrid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mlsgrid-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mlsgrid/data-model/mlsgrid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mlsgrid-data-model.yml
- group: build
  href: https://artifacts.apis.io/mlsgrid/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: build
  href: https://artifacts.apis.io/mlsgrid/packages/mlsgrid-packages.yml
  title: ''
  type: Packages
  url: packages/mlsgrid-packages.yml
- group: agent
  href: https://artifacts.apis.io/mlsgrid/llms/mlsgrid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mlsgrid-llms.txt
- group: agent
  href: https://artifacts.apis.io/mlsgrid/agentic-access/mlsgrid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mlsgrid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mlsgrid/security/mlsgrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mlsgrid-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mlsgrid/authentication/mlsgrid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mlsgrid-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.mlsgrid.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mlsgrid.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mlsgrid.com/master.md
- group: docs
  title: API Version 2.0
  type: Documentation
  url: https://docs.mlsgrid.com/api-documentation/api-version-2.0.md
- group: docs
  title: Documentation Sitemap
  type: Documentation
  url: https://docs.mlsgrid.com/sitemap.md
- group: other
  title: Resources and Guides
  type: Resources
  url: https://www.mlsgrid.com/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.mlsgrid.com/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.mlsgrid.com/termsofuse
- group: operate
  title: Contact MLS Grid
  type: Support
  url: https://www.mlsgrid.com/contact-us
- group: operate
  title: ''
  type: Support
  url: mailto:support@mlsgrid.com
- group: operate
  title: ''
  type: Contact
  url: mailto:info@mlsgrid.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mlsgrid
- group: docs
  title: RESO Data Dictionary
  type: Documentation
  url: https://www.reso.org/data-dictionary/
- group: docs
  title: RESO Web API Specification
  type: Documentation
  url: https://www.reso.org/reso-web-api/
- group: commercial
  href: https://artifacts.apis.io/mlsgrid/plans/mlsgrid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mlsgrid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mlsgrid/rate-limits/mlsgrid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mlsgrid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mlsgrid/finops/mlsgrid-finops.yml
  title: ''
  type: FinOps
  url: finops/mlsgrid-finops.yml
- group: design
  href: https://artifacts.apis.io/mlsgrid/vocabulary/mlsgrid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mlsgrid-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mlsgrid/rules/mlsgrid-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/mlsgrid-rules.yml
- group: agent
  href: https://artifacts.apis.io/mlsgrid/mcp/mlsgrid-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mlsgrid-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mlsgrid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mlsgrid/well-known/mlsgrid-well-known.yml
  title: ''
  type: X-WellKnownProbe
  url: well-known/mlsgrid-well-known.yml
- group: docs
  title: MLS Grid Web API 2.0 Reference
  type: APIReference
  url: https://docs.mlsgrid.com/api-documentation/api-version-2.0.md
- group: start
  title: Register and Activate a Data Consumer Account
  type: GettingStarted
  url: https://docs.mlsgrid.com/data-consumer-guides/how-to-register-and-activate-an-mls-grid-data-consumer-account.md
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://docs.mlsgrid.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/mlsgrid/terms/mlsgrid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mlsgrid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mlsgrid/privacy/mlsgrid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mlsgrid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mlsgrid/eligibility/mlsgrid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mlsgrid-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mlsgrid/ai-preferences/mlsgrid-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mlsgrid-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mlsgrid/data-license/mlsgrid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mlsgrid-data-license.yml
created: '2026-05-25T00:00:00.000Z'
description: The MLS Grid is a normalized, RESO-compliant data distribution platform that gives brokers, MLSs, and application vendors a single OData v4 Web API and one master data license agreement covering 50+ participating MLSs across the United States. Built on the RESO Data Dictionary, the MLS Grid Web API standardizes Property, Member, Office, OpenHouse, Media, and Lookup resources for IDX, VOW, broker-only, and product-development use cases, replacing the per-MLS RETS feed sprawl that historically burdened real-estate technology vendors.
examples:
- key_count: 2
  name: Mlsgrid List Properties Example
  slug: mlsgrid-list-properties-example
features:
- RESO Data Dictionary compliant entity model (Property, Member, Office, OpenHouse, Media, Lookup)
- RESO Web API compliant OData v4 surface with $select, $filter, $expand, $top, $count, @odata.nextLink
- Single Master Data License Agreement spanning all participating MLSs
- OAuth 2.0 bearer-token authentication with long-lived tokens
- Incremental replication via OriginatingSystemName + ModificationTimestamp pattern
- $expand=Media,Rooms,UnitTypes for nested resource replication on Property
- Standalone Media resource where the originating MLS permits (e.g. Northstar MLS)
- All date fields normalized to UTC
- Prefixed key fields (e.g. actris-1234567) to namespace records across MLSs
- MlgCanView flag for license-driven retention and deletion handling
- MlgCanUse array indicating allowed use cases (IDX, VOW, BO, PT)
- 50+ participating MLSs including ACTRIS, MRED, Northstar, NWMLS, REcolorado, MARIS, Heartland, Realtracs, OneKey
- Quarterly compliance audits and centralized vendor management
- Per-minute import cadence where the originating MLS permits
- Documented rate limits (2 RPS, 7,200/hour, 40,000/24h, 4 GB/hour) with HTTP 429 on violation
finops:
- has_sources: true
  method: derived
  name: Mlsgrid Finops
  primary_unit: ''
  service_category: ''
  slug: mlsgrid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mlsgrid.png
json_schemas:
- name: MLS Grid Media
  property_count: 15
  slug: mlsgrid-media
- name: MLS Grid Property
  property_count: 37
  slug: mlsgrid-property
jsonld:
- class_count: 24
  name: Mlsgrid Context
  property_count: 2
  slug: mlsgrid-context
layout: provider
modified: '2026-09-17'
name: Mlsgrid
nav: Providers
network: true
overview: 'Mlsgrid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Lookup API, Media API, Member API, and 4 more. Tagged areas include Real Estate, Property Listings, MLS, RESO, and Data Replication.


  The Mlsgrid catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Mlsgrid''s developer surface includes pricing, signup flow, FAQ, engineering blog, changelog, code examples, authentication, and 49 more developer resources.'
plans:
- name: Mlsgrid Plans Pricing
  plan_count: 2
  slug: mlsgrid-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: Mlsgrid Rate Limits
  slug: mlsgrid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mlsgrid — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: mlsgrid-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Mlsgrid API Rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 2
  slug: mlsgrid-rules
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 63.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.6
  coverage:
    artifact_dirs: 41
    catalog_earned: 83.0
    catalog_earned_first_party: 20.0
    catalog_gap: 32.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 45.5
    contract_quality: 75.8
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 63.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/mlsgrid/mlsgrid-2026-06-20T185627.png
security:
- kind: authentication
  name: Mlsgrid Authentication
  slug: mlsgrid-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mlsgrid Domain Security
  slug: mlsgrid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: mlsgrid-license-compliance
  slug: mlsgrid-license-compliance
  url: https://artifacts.apis.io/mlsgrid/skills/mlsgrid-license-compliance.md
- name: mlsgrid-media-download
  slug: mlsgrid-media-download
  url: https://artifacts.apis.io/mlsgrid/skills/mlsgrid-media-download.md
- name: mlsgrid-property-replication
  slug: mlsgrid-property-replication
  url: https://artifacts.apis.io/mlsgrid/skills/mlsgrid-property-replication.md
slug: mlsgrid
tags:
- Real Estate
- Property Listings
- MLS
- RESO
- Data Replication
- OData
- Housing
- Data Licensing
- IDX
- Property Data
website: https://www.mlsgrid.com/
---
