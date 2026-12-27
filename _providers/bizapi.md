---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: BizAPI Agentic Access
  operation_count: 2
  slug: bizapi-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: 'The public WordPress REST API (wp-json) of the BizAPI website at www.naics.com: the route index of the site''s content management system, catalogued as one site surface rather than as separate APIs.'
  name: BizAPI Website (WordPress REST)
  slug: naics-com-website-wordpress-rest
artifact_total: 32
collections:
- collection_type: open
  name: BizAPI Business Intelligence API
  slug: open-bizapi-business-intelligence-api
common:
- group: commercial
  href: https://artifacts.apis.io/bizapi/finops/bizapi-finops.yml
  title: ''
  type: FinOps
  url: finops/bizapi-finops.yml
- group: agent
  href: https://artifacts.apis.io/bizapi/agentic-access/bizapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bizapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bizapi/security/bizapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bizapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bizapi/authentication/bizapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bizapi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.naics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.naics.com/business-intelligence-api/
- group: start
  title: ''
  type: SignUp
  url: https://www.naics.com/bizapi-details/
- group: auth
  title: ''
  type: Authentication
  url: https://www.naics.com/business-intelligence-api/
- group: design
  href: https://artifacts.apis.io/bizapi/rules/bizapi-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/bizapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bizapi/vocabulary/bizapi-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/bizapi-vocabulary.yaml
- group: company
  title: ''
  type: Blog
  url: https://www.naics.com/feed/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.naics.com/business-intelligence-api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.naics.com/wp-content/uploads/2021/09/BizAPI-V2-Documentation.pdf
- group: start
  title: ''
  type: GettingStarted
  url: https://www.naics.com/business-intelligence-api/bizapi-documents/
- group: build
  title: ''
  type: Postman
  url: https://www.naics.com/wp-content/uploads/2021/09/NAICS-BizAPI-V2-Examples.postman_collection.json_.zip
- group: operate
  title: ''
  type: Support
  url: https://www.naics.com/contact-us/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.naics.com/data-layouts-pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.naics.com/privacypolicy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.naics.com/
- group: design
  href: https://artifacts.apis.io/bizapi/conventions/bizapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bizapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/bizapi/errors/bizapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bizapi-problem-types.yml
- group: start
  href: https://artifacts.apis.io/bizapi/sandbox/bizapi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bizapi-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bizapi/lifecycle/bizapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bizapi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bizapi/conformance/bizapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bizapi-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/bizapi/plans/bizapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bizapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bizapi/rate-limits/bizapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bizapi-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/bizapi/llms/bizapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bizapi-llms.txt
- group: agent
  href: https://artifacts.apis.io/bizapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/bizapi/json-schema/bizapi-company-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/bizapi-company-schema.json
- group: design
  href: https://artifacts.apis.io/bizapi/json-structure/bizapi-company-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/bizapi-company-structure.json
- group: design
  href: https://artifacts.apis.io/bizapi/json-ld/bizapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bizapi-context.jsonld
- group: build
  href: https://artifacts.apis.io/bizapi/examples/bizapi-company-example.json
  title: ''
  type: Examples
  url: examples/bizapi-company-example.json
- group: design
  href: https://artifacts.apis.io/bizapi/data-model/bizapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bizapi-data-model.yml
- group: other
  href: https://artifacts.apis.io/bizapi/privacy/bizapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bizapi-privacy-policy.yml
created: '2025-02-24'
description: BizAPI is a real-time Business Intelligence API from the NAICS Association that provides firmographic data on over 220 million US and international business entities. It enables businesses to enrich CRM records, power customer acquisition workflows, and append NAICS codes, SIC codes, DUNS numbers, company details, sales volume, employee counts, and corporate hierarchy information to any business record via a simple REST API.
examples:
- key_count: 34
  name: BizAPI Company Example
  slug: bizapi-company-example
features:
- description: Returns live firmographic data on over 220 million US and international business entities in real time.
  name: Real-Time Firmographic Data
- description: Provides 6-digit NAICS codes and 4- and 8-digit SIC codes for industry classification of business entities.
  name: NAICS and SIC Classification
- description: Returns D&B DUNS numbers enabling universal business entity identification and credit data linkage.
  name: DUNS Number Lookup
- description: Exposes parent, domestic ultimate, and global ultimate company relationships with DUNS and name fields.
  name: Corporate Hierarchy
- description: Designed to integrate with CRMs, SFAs, and internal systems to append firmographic data to business records.
  name: CRM Enrichment
- description: Includes a /cosearchtest endpoint that returns fake data without consuming API credits for development and testing.
  name: Sandbox Test Endpoint
finops:
- has_sources: false
  method: generated
  name: BizAPI Finops
  primary_unit: request
  service_category: API
  slug: bizapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bizapi.png
integrations:
- description: Integrate BizAPI with Salesforce CRM to auto-append firmographic data to account and lead records.
  name: Salesforce
- description: Enrich HubSpot company records with NAICS, SIC, DUNS, and financial indicators via BizAPI.
  name: HubSpot
- description: Append industry classification and company size data to Marketo lead records for segmentation and scoring.
  name: Marketo
- description: Connect BizAPI to Dynamics 365 to surface firmographic context on accounts and contacts.
  name: Microsoft Dynamics
json_schemas:
- name: BizAPI Company
  property_count: 34
  slug: bizapi-company
json_structures:
- name: BizAPI Company Structure
  property_count: 34
  slug: bizapi-company-structure
jsonld:
- class_count: 34
  name: Bizapi Context
  property_count: 0
  slug: bizapi-context
layout: provider
modified: '2026-08-14'
name: BizAPI
nav: Providers
network: true
overview: 'BizAPI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Business Intelligence, Company Data, CRM, Firmographic Data, and NAICS.


  The BizAPI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  BizAPI''s developer surface includes authentication, documentation, signup flow, engineering blog, API reference, getting-started guide, support, and 27 more developer resources.'
plans:
- name: BizAPI Plans Pricing
  plan_count: 0
  slug: bizapi-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: BizAPI Rate Limits
  slug: bizapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BizAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: bizapi-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: BizAPI API Rules
  rule_count: 35
  severity_counts:
    error: 13
    hint: 0
    info: 5
    warn: 17
  slug: bizapi-spectral-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.51
  coverage:
    artifact_dirs: 34
    catalog_earned: 57.0
    catalog_earned_first_party: 8.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 20.5
    developer_ergonomics: 69.2
    discoverability: 57.1
    operational_transparency: 31.0
  previous_composite: 38.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bizapi/bizapi-2026-06-20T173328.png
security:
- kind: authentication
  name: BizAPI Authentication
  slug: bizapi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BizAPI Domain Security
  slug: bizapi-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: Append firmographic data to a company record
  slug: bizapi-append-company-record
  url: https://artifacts.apis.io/bizapi/skills/bizapi-append-company-record.md
- name: Resolve a company's corporate family tree
  slug: bizapi-resolve-corporate-hierarchy
  url: https://artifacts.apis.io/bizapi/skills/bizapi-resolve-corporate-hierarchy.md
- name: Validate a BizAPI integration in the sandbox without spending credits
  slug: bizapi-validate-integration-in-sandbox
  url: https://artifacts.apis.io/bizapi/skills/bizapi-validate-integration-in-sandbox.md
slug: bizapi
tags:
- Business Intelligence
- Company Data
- CRM
- Firmographic Data
- NAICS
- SIC
use_cases:
- description: Append NAICS codes, DUNS numbers, employee counts, and sales volume to company records in CRM and SFA systems.
  name: CRM Data Enrichment
- description: Identify and qualify business prospects by searching firmographic data to match against target industry and size criteria.
  name: Customer Acquisition
- description: Analyze business landscapes by querying firmographic data across industries, geographies, and corporate hierarchies.
  name: Market Research
- description: Enrich inbound leads with firmographic attributes to power scoring models that prioritize high-value accounts.
  name: Lead Scoring
- description: Verify business identity, location, and corporate hierarchy for compliance and due diligence workflows.
  name: Compliance Verification
website: https://www.naics.com/
---
