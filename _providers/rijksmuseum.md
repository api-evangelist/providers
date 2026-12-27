---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    error_semantics: derived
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Rijksmuseum Agentic Access
  operation_count: 5
  slug: rijksmuseum-agentic-access
  summary_line: 5 operations
api_count: 5
apis:
- description: Standards-based bulk harvesting endpoint implementing the Open Archives Initiative Protocol for Metadata Harvesting (OAI-PMH 2.0). Supports ListRecords, GetRecord, ListMetadataFormats, ListSets, and L
  name: OAI-PMH Harvesting API
  slug: oai-pmh-harvesting-api
- baseURL: https://www.rijksmuseum.nl/api
  baseurl_source: declared
  description: Search and browse the Rijksmuseum collection.
  name: Rijksmuseum Collection API
  slug: rijksmuseum-collection-api
- baseURL: https://www.rijksmuseum.nl/api
  baseurl_source: declared
  description: Deep-zoom tile pyramids for object web images.
  name: Rijksmuseum Images API
  slug: rijksmuseum-images-api
- baseURL: https://www.rijksmuseum.nl/api
  baseurl_source: declared
  description: Retrieve the full record for a single object.
  name: Rijksmuseum Object Details API
  slug: rijksmuseum-object-details-api
- baseURL: https://www.rijksmuseum.nl/api
  baseurl_source: declared
  description: Rijksstudio sets curated by Rijksmuseum's online community.
  name: Rijksmuseum User Generated Content API
  slug: rijksmuseum-user-generated-content-api
artifact_total: 34
collections:
- collection_type: open
  name: Rijksmuseum Collection API
  slug: open-rijksmuseum-collection-api
- collection_type: open
  name: Rijksmuseum Collection API
  slug: open-rijksmuseum-collection
- collection_type: open
  name: Rijksmuseum Collection Images API
  slug: open-rijksmuseum-images-api
- collection_type: open
  name: Rijksmuseum Collection Object Details API
  slug: open-rijksmuseum-object-details-api
- collection_type: open
  name: Rijksmuseum Collection User Generated Content API
  slug: open-rijksmuseum-user-generated-content-api
- collection_type: open
  name: Rijksmuseum Usersets API
  slug: open-rijksmuseum-user-sets
common:
- group: agent
  href: https://artifacts.apis.io/rijksmuseum/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rijksmuseum/rules/rijksmuseum-rules.yml
  title: ''
  type: Spectral
  url: rules/rijksmuseum-rules.yml
- group: design
  href: https://artifacts.apis.io/rijksmuseum/rules/rijksmuseum-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/rijksmuseum-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/rijksmuseum/json-ld/rijksmuseum-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rijksmuseum-context.jsonld
- group: design
  href: https://artifacts.apis.io/rijksmuseum/data-model/rijksmuseum-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rijksmuseum-data-model.yml
- group: design
  href: https://artifacts.apis.io/rijksmuseum/errors/rijksmuseum-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rijksmuseum-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rijksmuseum/conformance/rijksmuseum-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rijksmuseum-conformance.yml
- group: other
  href: https://artifacts.apis.io/rijksmuseum/hosts/rijksmuseum-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rijksmuseum-hosts.yml
- group: build
  href: https://artifacts.apis.io/rijksmuseum/integrations/rijksmuseum-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rijksmuseum-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rijksmuseum/vendors/rijksmuseum-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rijksmuseum-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.rijksmuseum.nl/en/support
- group: start
  title: ''
  type: SignUp
  url: https://www.rijksmuseum.nl/en/groups/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rijksmuseum.nl/en/footer/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.rijksmuseum.nl/en/press
- group: company
  title: ''
  type: Blog
  url: https://www.rijksmuseum.nl/en/stories
- group: agent
  href: https://artifacts.apis.io/rijksmuseum/agentic-access/rijksmuseum-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rijksmuseum-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rijksmuseum/security/rijksmuseum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rijksmuseum-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rijksmuseum/authentication/rijksmuseum-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rijksmuseum-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.rijksmuseum.nl/en
- group: docs
  title: ''
  type: Documentation
  url: https://data.rijksmuseum.nl/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rijksmuseum
- group: start
  title: Rijksstudio Account For API Key
  type: Signup
  url: https://www.rijksmuseum.nl/en/rijksstudio
- group: commercial
  href: https://artifacts.apis.io/rijksmuseum/plans/rijksmuseum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rijksmuseum-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rijksmuseum/rate-limits/rijksmuseum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rijksmuseum-rate-limits.yml
- group: commercial
  title: Information And Data Policy
  type: TermsOfService
  url: https://www.rijksmuseum.nl/en/data/policy
- group: commercial
  title: Public Domain Mark For Most Object Images
  type: License
  url: https://creativecommons.org/publicdomain/mark/1.0/
- group: commercial
  title: CC-BY For Photography Of The Building And Modern Work
  type: License
  url: https://creativecommons.org/licenses/by/4.0/
- group: other
  title: Open Data Policy
  type: Knowledge
  url: https://www.rijksmuseum.nl/en/data/policy
- group: design
  href: https://artifacts.apis.io/rijksmuseum/vocabulary/rijksmuseum-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rijksmuseum-vocabulary.yml
- group: build
  title: LIDO (Lightweight Information Describing Objects)
  type: Integrations
  url: https://lido-schema.org/
- group: build
  title: Europeana Data Model (EDM)
  type: Integrations
  url: https://pro.europeana.eu/edm-documentation
- group: build
  title: Dublin Core
  type: Integrations
  url: https://www.dublincore.org/specifications/dublin-core/
- group: build
  title: Linked Art
  type: Integrations
  url: https://linked.art/
- group: build
  title: IIIF
  type: Integrations
  url: https://iiif.io/
- group: build
  title: aio_oai_repo — Configurable OAI-PMH Repository Library (Python)
  type: Tools
  url: https://github.com/Rijksmuseum/aio_oai_repo
- group: build
  title: MCP Server (Community — Artwork Exploration And Analysis)
  type: Tools
  url: https://github.com/r-huijts/rijksmuseum-mcp
- group: build
  title: MCP Server (Community — Semantic Search, Provenance, Similarity, Spatial Reasoning)
  type: Tools
  url: https://github.com/kintopp/rijksmuseum-mcp-plus
- group: build
  title: MCP Client (Community — Web Client For MCP+ Server)
  type: Tools
  url: https://github.com/kintopp/rijksmuseum-mcp-client
- group: build
  title: MCP Server (Community — OAI-PMH Harvesting)
  type: Tools
  url: https://github.com/lwsinclair/rijksmuseum-mcp-oaipmh
- group: build
  title: MCP Server (Community — Iconclass Semantic Search)
  type: Tools
  url: https://github.com/kintopp/rijksmuseum-iconclass-mcp
- group: build
  title: MCP Server (Community — Multi-Museum Imagery, Includes Rijksmuseum)
  type: Tools
  url: https://github.com/chandhoke/archival-imagery-mcp
- group: build
  title: PHP Client (Community)
  type: SDKs
  url: https://github.com/hay/rijksmuseumapi
- group: build
  title: Python Client (Community)
  type: SDKs
  url: https://github.com/yutongquan/rijksmuseum_py
- group: build
  title: SimpleOAIHarvester — Reference Harvester Script
  type: CodeExamples
  url: https://github.com/Q42/SimpleOAIHarvester
- group: commercial
  href: https://artifacts.apis.io/rijksmuseum/terms/rijksmuseum-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rijksmuseum-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rijksmuseum/eligibility/rijksmuseum-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rijksmuseum-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rijksmuseum/data-license/rijksmuseum-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rijksmuseum-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: Documentation pages exist but no OpenAPI/AsyncAPI/GraphQL spec was found after probing common spec URLs.
  evidence:
  - status: 404
    url: https://data.rijksmuseum.nl/openapi.json
  - status: 404
    url: https://data.rijksmuseum.nl/openapi.yaml
  - status: 404
    url: https://data.rijksmuseum.nl/swagger.json
  - status: 404
    url: https://data.rijksmuseum.nl/v1/openapi.json
  - status: 404
    url: https://data.rijksmuseum.nl/api-docs
  - status: 404
    url: https://data.rijksmuseum.nl/redoc
  - status: 200
    url: https://data.rijksmuseum.nl/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Rijksmuseum is the Dutch national museum dedicated to Dutch arts and history, located in Amsterdam. Its RijksData open-data programme exposes more than 800,000 collection object metadata records, 600,000+ public-domain images, 320,000 bibliographic records, 160,000 actor / institution records, and 70,000 controlled-vocabulary terms through a family of JSON-based REST APIs, an OAI-PMH harvesting endpoint, IIIF tile services, and linked-data dumps.
examples:
- key_count: 3
  name: Rijksmuseum Get Collection Object Example
  slug: rijksmuseum-get-collection-object-example
- key_count: 3
  name: Rijksmuseum Get Collection Object Tiles Example
  slug: rijksmuseum-get-collection-object-tiles-example
- key_count: 3
  name: Rijksmuseum Get User Set Example
  slug: rijksmuseum-get-user-set-example
- key_count: 3
  name: Rijksmuseum List User Sets Example
  slug: rijksmuseum-list-user-sets-example
- key_count: 3
  name: Rijksmuseum Search Collection Example
  slug: rijksmuseum-search-collection-example
image: https://www.rijksmuseum.nl/assets/site/img/logo.png
json_schemas:
- name: Rijksmuseum Art Object
  property_count: 46
  slug: rijksmuseum-art-object
- name: Rijksmuseum Art Object Summary
  property_count: 12
  slug: rijksmuseum-art-object-summary
- name: Rijksmuseum Image Tiles
  property_count: 1
  slug: rijksmuseum-image-tiles
- name: Rijksstudio User Set
  property_count: 11
  slug: rijksmuseum-user-set
- name: Rijksstudio User Set Summary
  property_count: 10
  slug: rijksmuseum-user-set-summary
json_structures:
- name: Rijksmuseum Art Object Structure
  property_count: 46
  slug: rijksmuseum-art-object-structure
- name: Rijksmuseum Art Object Summary Structure
  property_count: 12
  slug: rijksmuseum-art-object-summary-structure
- name: Rijksmuseum Image Tiles Structure
  property_count: 1
  slug: rijksmuseum-image-tiles-structure
- name: Rijksmuseum User Set Structure
  property_count: 11
  slug: rijksmuseum-user-set-structure
- name: Rijksmuseum User Set Summary Structure
  property_count: 10
  slug: rijksmuseum-user-set-summary-structure
jsonld:
- class_count: 51
  name: Rijksmuseum Context
  property_count: 17
  slug: rijksmuseum-context
layout: provider
modified: '2026-10-06'
name: Rijksmuseum
nav: Providers
network: true
overview: 'Rijksmuseum is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Collection API, Images API, Object Details API, and 2 more. Tagged areas include Museums, Cultural Heritage, Open Data, Linked Data, and OAI-PMH.


  The Rijksmuseum catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Rijksmuseum''s developer surface includes support, signup flow, engineering blog, authentication, documentation, tooling, code examples, and 40 more developer resources.'
plans:
- name: Rijksmuseum Plans Pricing
  plan_count: 1
  slug: rijksmuseum-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Rijksmuseum Rate Limits
  slug: rijksmuseum-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Rijksmuseum — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: rijksmuseum-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Rijksmuseum API Rules
  rule_count: 15
  severity_counts:
    error: 6
    hint: 0
    info: 3
    warn: 6
  slug: rijksmuseum-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 13.3
      score: 23.1
      weight: 0.15
    base: 35.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.98
  coverage:
    artifact_dirs: 32
    catalog_earned: 74.0
    catalog_earned_first_party: 0.0
    catalog_gap: 41.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 35.4
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/rijksmuseum/rijksmuseum-2026-06-20T193120.png
security:
- kind: authentication
  name: Rijksmuseum Authentication
  slug: rijksmuseum-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Rijksmuseum Domain Security
  slug: rijksmuseum-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rijksmuseum
tags:
- Museums
- Cultural Heritage
- Open Data
- Linked Data
- OAI-PMH
- IIIF
- Dutch Heritage
- Public APIs
- Art
website: https://www.rijksmuseum.nl/en
---
