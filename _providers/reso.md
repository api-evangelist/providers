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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: The RESO Web API is the ratified transport standard for real estate data, defined as a profile of OData 4.0/4.01 (Web API Core 2.0.0 and 2.1.0). Servers MUST expose an OData XML metadata document at /
  name: RESO Web API
  slug: reso-web-api
- description: The RESO Cloud MCP Server is the one production API endpoint RESO itself operates. It speaks the Model Context Protocol over Streamable HTTP at https://services.reso.org/mcp and exposes the RESO toolc
  name: RESO Cloud MCP Server
  slug: reso-cloud-mcp
- baseURL: https://api.reso.org
  baseurl_source: declared
  description: The Entityevent API from RESO (Real Estate Standards Organization), for entityevent.
  name: RESO (Real Estate Standards Organization) Entityevent API
  phrasing_intents:
  - id: get_EntityEvent
    intent: Replicate entity events
    question: How do I pull the latest entity events from a data source?
  phrasing_ops: 1
  slug: reso-entityevent-api
- baseURL: https://api.reso.org
  baseurl_source: declared
  description: The Lookup API from RESO (Real Estate Standards Organization), for lookup.
  name: RESO (Real Estate Standards Organization) Lookup API
  phrasing_intents:
  - id: get_Lookup
    intent: Look up a RESO Web API endpoint
    question: Which RESO Web API endpoint should I call for a particular lookup?
  phrasing_ops: 1
  slug: reso-lookup-api
- baseURL: https://api.reso.org
  baseurl_source: declared
  description: The Member API from RESO (Real Estate Standards Organization), for member.
  name: RESO (Real Estate Standards Organization) Member API
  phrasing_intents:
  - id: get_Member
    intent: Get the current member record
    question: How do I look up my own RESO member record?
  phrasing_ops: 1
  slug: reso-member-api
- baseURL: https://api.reso.org
  baseurl_source: declared
  description: The Property API from RESO (Real Estate Standards Organization), for property.
  name: RESO (Real Estate Standards Organization) Property API
  phrasing_intents:
  - id: delete_Property
    intent: Delete a property listing
    question: How do I remove a property from the listing?
  - id: get_Property
    intent: List real estate properties
    question: What properties are listed in the RESO Web API?
  - id: patch_Property
    intent: Change a property's price
    question: Can I update just the price of a property?
  - id: post_Property
    intent: Add a property listing
    question: How do I add a new property to the listing?
  phrasing_ops: 4
  slug: reso-property-api
- baseURL: https://api.reso.org
  baseurl_source: declared
  description: The Resourcenotfound API from RESO (Real Estate Standards Organization), for resourcenotfound.
  name: RESO (Real Estate Standards Organization) Resourcenotfound API
  phrasing_intents:
  - id: get_ResourceNotFound
    intent: Get the RESO Web API Core Specification
    question: Where is the RESO Web API Core Specification?
  phrasing_ops: 1
  slug: reso-resourcenotfound-api
- baseURL: https://api.reso.org
  baseurl_source: declared
  description: The Rules API from RESO (Real Estate Standards Organization), for rules.
  name: RESO (Real Estate Standards Organization) Rules API
  phrasing_intents:
  - id: get_Rules
    intent: Filter RESO rule enforcement rules
    question: Which RESO rules reject a listing price that is too low?
  phrasing_ops: 1
  slug: reso-rules-api
- baseURL: https://api.reso.org
  baseurl_source: declared
  description: The Webhooks API from RESO (Real Estate Standards Organization), for webhooks.
  name: RESO (Real Estate Standards Organization) Webhooks API
  phrasing_intents:
  - id: post_webhooks
    intent: Send a RESO EntityEvent to a consumer
    question: How does a producer send a listing change to a consumer's RESO webhook?
  phrasing_ops: 1
  slug: reso-webhooks-api
artifact_total: 31
asyncapis:
- description: ''
  name: Reso Webhooks
  slug: reso-webhooks
collections:
- collection_type: open
  name: API Collection
  slug: open-reso-dd-1
- collection_type: open
  name: API Collection
  slug: open-reso-dd-2
- collection_type: open
  name: API Collection
  slug: open-reso-dd-2
common:
- group: design
  href: https://artifacts.apis.io/reso/rules/reso-rules.yml
  title: ''
  type: Spectral
  url: rules/reso-rules.yml
- group: design
  href: https://artifacts.apis.io/reso/json-ld/reso-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reso-context.jsonld
- group: design
  href: https://artifacts.apis.io/reso/vocabulary/reso-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reso-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/reso/finops/reso-finops.yml
  title: ''
  type: FinOps
  url: finops/reso-finops.yml
- group: other
  href: https://artifacts.apis.io/reso/hosts/reso-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reso-hosts.yml
- group: build
  href: https://artifacts.apis.io/reso/integrations/reso-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/reso-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/reso/vendors/reso-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reso-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/reso/plans/reso-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reso-plans-pricing.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/RESOStandards/reso-tools/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/RESOStandards/reso-tools/releases
- group: auth
  href: https://artifacts.apis.io/reso/security/reso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reso-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reso.org/
- group: company
  title: ''
  type: About
  url: https://www.reso.org/about-reso/
- group: docs
  title: ''
  type: Documentation
  url: https://transport.reso.org/
- group: docs
  title: RESO specifications directory
  type: Specification
  url: https://www.reso.org/specs/
- group: docs
  title: RESO Common Format (RCP-25)
  type: Specification
  url: https://github.com/RESOStandards/transport/blob/main/proposals/reso-common-format.md
- group: docs
  title: Web API Validation Expressions (RCP-19)
  type: Specification
  url: https://github.com/RESOStandards/transport/blob/main/proposals/validation-expressions.md
- group: other
  title: ''
  type: DataDictionary
  url: https://www.reso.org/data-dictionary/
- group: other
  title: RESO Data Dictionary Wiki
  type: DataDictionary
  url: https://dd.reso.org/
- group: other
  title: Universal Parcel Identifier (UPI) 2.0, URN-based
  type: Identifiers
  url: https://www.reso.org/universal-parcel-identifier/
- group: build
  title: RESO UPI Builder
  type: Tooling
  url: https://upi.reso.org/builder/
- group: auth
  title: ''
  type: Certification
  url: https://www.reso.org/certification/
- group: auth
  title: RESO Analytics certification portal and endorsement directory
  type: Certification
  url: https://certification.reso.org/
- group: commercial
  title: RESO certification fee schedule (complimentary for members)
  type: Pricing
  url: https://www.reso.org/certification-fee-schedule/
- group: other
  title: ''
  type: Membership
  url: https://www.reso.org/membership/
- group: commercial
  title: RESO End-user License Agreement gating spec downloads from reso.org
  type: TermsOfService
  url: https://www.reso.org/eula/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RESOStandards
- group: company
  title: ''
  type: Blog
  url: https://www.reso.org/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.reso.org/feed/
- group: other
  title: NAR Policy Statement 7.90 - RESO Standards implementation requirement for association-owned MLSs
  type: Regulation
  url: https://www.nar.realtor/handbook-on-multiple-listing-policy/operational-issues-section-12-real-estate-transaction-standards-rets-policy-statement-790
- group: other
  title: RESO developer and certification contact
  type: Email
  url: mailto:dev@reso.org
- group: start
  title: RESO Tools - developer portal for the open-source RESO toolchain
  type: DeveloperPortal
  url: https://tools.reso.org/
- group: docs
  title: RESO Data Dictionary Wiki - per-resource, per-field reference
  type: APIReference
  url: https://dd.reso.org/
- group: start
  title: RESO developer resources
  type: GettingStarted
  url: https://www.reso.org/developer-resources/
- group: operate
  title: ''
  type: Support
  url: https://www.reso.org/support/
- group: operate
  title: RESO developer FAQs
  type: HelpCenter
  url: https://www.reso.org/developer-faqs/
- group: start
  title: Join RESO (membership is the gate on certification, not on reading the standards)
  type: SignUp
  url: https://www.reso.org/join/
- group: operate
  title: RESO Transport specifications - 7 ratified standards and 14 in-progress change proposals
  type: Roadmap
  url: https://transport.reso.org/
- group: operate
  title: RESO Tools release notes
  type: ChangeLog
  url: https://tools.reso.org/releases/
- group: operate
  href: https://artifacts.apis.io/reso/changelog/reso-changelog.yml
  title: Structured changelog - tooling releases, specification ratifications and policy milestones
  type: ChangeLog
  url: changelog/reso-changelog.yml
- group: design
  href: https://artifacts.apis.io/reso/lifecycle/reso-lifecycle.yml
  title: Versioning policy, ratification process, deprecation notices and endorsement expiry
  type: Lifecycle
  url: lifecycle/reso-lifecycle.yml
- group: operate
  title: RESO versioning and breaking-change policy (the deprecation model for the standards)
  type: Deprecation
  url: https://transport.reso.org/versioning/
- group: design
  href: https://artifacts.apis.io/reso/conventions/reso-conventions.yml
  title: RESO Web API cross-cutting conventions
  type: Conventions
  url: conventions/reso-conventions.yml
- group: design
  href: https://artifacts.apis.io/reso/errors/reso-problem-types.yml
  title: OData JSON error envelope and Web API Core response-code table
  type: ErrorCatalog
  url: errors/reso-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/reso/authentication/reso-authentication.yml
  title: RESO authentication profile
  type: Authentication
  url: authentication/reso-authentication.yml
- group: design
  href: https://artifacts.apis.io/reso/conformance/reso-conformance.yml
  title: Cross-cutting standards the RESO Web API profile conforms to
  type: Conformance
  url: conformance/reso-conformance.yml
- group: build
  href: https://artifacts.apis.io/reso/packages/reso-packages.yml
  title: First-party RESO client libraries and tools across npm, Packagist and GitHub Releases
  type: Packages
  url: packages/reso-packages.yml
- group: build
  href: https://artifacts.apis.io/reso/packages/reso-packages.yml
  title: Official RESO SDKs - TypeScript (@reso-standards/*), PHP (reso/reso-php), Java (RESO Commander)
  type: SDKs
  url: packages/reso-packages.yml
- group: build
  href: https://artifacts.apis.io/reso/cli/reso-cli.yml
  title: reso-cert certification CLI, reso-mcp and the legacy RESO Commander
  type: CLI
  url: cli/reso-cli.yml
- group: start
  href: https://artifacts.apis.io/reso/sandbox/reso-sandbox.yml
  title: Self-hosted RESO reference server, seeded synthetic data and compliance profiles
  type: Sandbox
  url: sandbox/reso-sandbox.yml
- group: design
  href: https://artifacts.apis.io/reso/components/reso-components.yml
  title: Prebuilt client-side surfaces - web client, desktop client, proxy and the UPI Builder
  type: Components
  url: components/reso-components.yml
- group: design
  href: https://artifacts.apis.io/reso/data-model/reso-data-model.yml
  title: Derived Data Dictionary 2.1 entity-relationship graph
  type: DataModel
  url: data-model/reso-data-model.yml
- group: design
  href: https://artifacts.apis.io/reso/asyncapi/reso-webhooks.yml
  title: Certify a server against RESO standards
  type: Webhooks
  url: asyncapi/reso-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/reso/llms/reso-llms.txt
  title: Generated llms.txt for RESO (RESO publishes none)
  type: LLMsTxt
  url: llms/reso-llms.txt
- group: auth
  href: https://artifacts.apis.io/reso/security/reso-security-audit.yml
  title: RESO Tools published security audit log (findings, severities and accepted risks)
  type: SecurityAudit
  url: security/reso-security-audit.yml
- group: auth
  title: RESO Security Audit Log
  type: SecurityAudit
  url: https://tools.reso.org/security/
- group: commercial
  href: https://artifacts.apis.io/reso/terms/reso-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reso-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/reso/deprecation/reso-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/reso-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/reso/eligibility/reso-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reso-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/reso/data-license/reso-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reso-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: Provider documentation pages are rendered via JavaScript, preventing machine-readable spec extraction.
  evidence:
  - status: 200
    url: https://www.reso.org/reso-web-api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-26'
description: 'RESO, the Real Estate Standards Organization, is the United States industry body that writes and certifies the machine-readable contract for residential real estate data. It publishes the RESO Data Dictionary (the field, enumeration and lookup vocabulary) and the RESO Web API (an OData 4.0/4.01 profile, Web API Core 2.0.0 ratified Jan 2021 and 2.1.0 ratified Dec 2023), plus the RESO Common Format, EntityEvent replication, Push Replication with Webhooks, Validation Expressions and the URN-based Universal Parcel Identifier (UPI). NAR Policy Statement 7.90 requires MLSs owned and operated by associations of REALTORS to implement the Data Dictionary and the Web API and to adopt new releases within one year of ratification, which makes this the only mandated machine-readable API contract in the API Evangelist sector study that is imposed by an industry body rather than a regulator. RESO itself operates no production API and holds no listing data: it certifies other people''s servers.
  Its specifications, reference OData EDMX metadata and Data Dictionary JSON are freely and anonymously downloadable from transport.reso.org and the RESOStandards GitHub organization (a EULA click-through wraps the reso.org copies), and the certification directory at reso.org/certificates and certification.reso.org is public without login. Reachability is the separate fact: a RESO-certified endpoint is run by a local MLS, and credentials for it are issued only after a data licence with that MLS is signed, so certification here means conformance, never public access.'
finops:
- has_sources: true
  method: derived
  name: RESO (Real Estate Standards Organization) Finops
  primary_unit: membership dues
  service_category: ''
  slug: reso-finops
  template: false
image: https://www.reso.org/wp-content/uploads/2021/04/RESO-Logo-Fullname_Horizontal_Blue.png
json_schemas:
- name: GetEntityeventResponse
  property_count: 5
  slug: reso-get-entityevent-response
- name: GetRulesResponse
  property_count: 8
  slug: reso-get-rules-response
- name: PatchPropertyResponse
  property_count: 9
  slug: reso-patch-property-response
- name: PostPropertyRequest
  property_count: 4
  slug: reso-post-property-request
- name: PostPropertyResponse
  property_count: 9
  slug: reso-post-property-response
- name: PostWebhooksRequest
  property_count: 5
  slug: reso-post-webhooks-request
jsonld:
- class_count: 8
  name: Reso Context
  property_count: 20
  slug: reso-context
layout: provider
mcp_servers:
- description: Remote MCP server at services.reso.org; 10 tools listed.
  name: RESO MCP server manifest (hosted cloud server + local stdio server)
  slug: reso-mcp-server-manifest-hosted-cloud-server-local-stdio-server
modified: '2026-07-26'
name: RESO (Real Estate Standards Organization)
nav: Providers
network: true
overview: 'RESO (Real Estate Standards Organization) is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Entityevent API, Lookup API, Member API, and 6 more. Tagged areas include Real Estate, United States, RESO, MLS, and Property Listings.


  The RESO (Real Estate Standards Organization) catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  RESO (Real Estate Standards Organization)''s developer surface includes documentation, pricing, engineering blog, API reference, getting-started guide, support, signup flow, and 53 more developer resources.'
plans:
- name: RESO (Real Estate Standards Organization) Plans Pricing
  plan_count: 11
  slug: reso-plans-pricing
- name: RESO (Real Estate Standards Organization) Price Estimates
  plan_count: 0
  slug: reso-price-estimates
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: RESO (Real Estate Standards Organization) API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: reso-rules
scopes:
- name: RESO (Real Estate Standards Organization) Scopes
  scope_count: 0
  slug: reso-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.17
  coverage:
    artifact_dirs: 43
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 39.9
    developer_ergonomics: 79.1
    discoverability: 71.7
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 56.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reso/reso-2026-08-17T081530.png
security:
- kind: authentication
  name: RESO (Real Estate Standards Organization) Authentication
  slug: reso-authentication
  summary_line: oauth2/http · 3 schemes
- kind: domain-security
  name: RESO (Real Estate Standards Organization) Domain Security
  slug: reso-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: certify-a-server-against-reso-standards
  slug: reso-certify-a-server
  url: https://artifacts.apis.io/reso/skills/reso-certify-a-server.md
- name: query-a-reso-certified-web-api-server
  slug: reso-query-a-certified-server
  url: https://artifacts.apis.io/reso/skills/reso-query-a-certified-server.md
- name: replicate-a-reso-feed-with-entityevent-and-webhooks
  slug: reso-replicate-with-entityevent
  url: https://artifacts.apis.io/reso/skills/reso-replicate-with-entityevent.md
slug: reso
tags:
- Real Estate
- United States
- RESO
- MLS
- Property Listings
- Data Standards
- OData
- Industry Body
- IDX
- PropTech
website: https://www.reso.org/
---
