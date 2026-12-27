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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Wikidata Agentic Access
  operation_count: 11
  slug: wikidata-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 1
apis:
- description: The MediaWiki Action API provides batch entity retrieval, editing, and search for Wikidata via wbgetentities, wbsearchentities, wbeditentity, and other actions. Supports up to 50 entities per request.
  name: MediaWiki Action API
  slug: mediawiki-action-api
- description: The Wikidata Query Service provides a SPARQL 1.1 endpoint at query.wikidata.org for running complex graph queries over the full Wikidata knowledge base. Supports federated queries, GeoSPARQL, and time
  name: SPARQL Query Service
  slug: sparql-query-service
- description: The Wikidata Linked Data Interface provides individual entity data via content negotiation at http://www.wikidata.org/entity/{QID}. Supports JSON, JSON-LD, RDF/XML, Turtle, and N-Triples output format
  name: Linked Data Interface
  slug: linked-data-interface
- description: The Wikimedia Event Stream provides real-time Server-Sent Events (SSE) for Wikidata changes, revision creations, and page events. Available at stream.wikimedia.org. Ideal for monitoring Wikidata edits
  name: Recent Changes Event Stream
  slug: event-stream
- baseURL: https://www.wikidata.org/w/rest.php/wikibase/v0
  baseurl_source: declared
  description: Description management
  name: Wikidata Descriptions API
  phrasing_intents:
  - id: getItemDescription
    intent: Get an item's description in a language
    question: How do I get the description of a Wikidata item in a given language?
  phrasing_ops: 1
  slug: wikidata-descriptions-api
- baseURL: https://www.wikidata.org/w/rest.php/wikibase/v0
  baseurl_source: declared
  description: Wikidata item (Q-entity) operations
  name: Wikidata Items API
  phrasing_intents:
  - id: getItem
    intent: Get a Wikidata item
    question: What labels, descriptions and statements does a Wikidata item have?
  - id: patchItem
    intent: Edit a Wikidata item
    question: How do I add a statement to an existing Wikidata item?
  - id: createItem
    intent: Create a Wikidata item
    question: How do I create a new Wikidata item for a new entity?
  phrasing_ops: 3
  slug: wikidata-items-api
- baseURL: https://www.wikidata.org/w/rest.php/wikibase/v0
  baseurl_source: declared
  description: Label management
  name: Wikidata Labels API
  phrasing_intents:
  - id: getItemLabel
    intent: Get an item's label in a language
    question: What is the English label of a Wikidata item?
  - id: setItemLabel
    intent: Set an item's label in a language
    question: How do I change the label of a Wikidata item?
  phrasing_ops: 2
  slug: wikidata-labels-api
- baseURL: https://www.wikidata.org/w/rest.php/wikibase/v0
  baseurl_source: declared
  description: Wikidata property (P-entity) operations
  name: Wikidata Properties API
  phrasing_intents:
  - id: getProperty
    intent: Get a Wikidata property
    question: What labels and descriptions does a Wikidata property have?
  phrasing_ops: 1
  slug: wikidata-properties-api
- baseURL: https://www.wikidata.org/w/rest.php/wikibase/v0
  baseurl_source: declared
  description: Statement (claim) operations
  name: Wikidata Statements API
  phrasing_intents:
  - id: getItemStatements
    intent: Get all statements for a Wikidata item
    question: What claims does a Wikidata item have?
  - id: addItemStatement
    intent: Add a claim to a Wikidata item
    question: How do I add a new fact to a Wikidata item?
  - id: getStatement
    intent: Get one statement by its ID
    question: What does a specific Wikidata statement say?
  - id: deleteStatement
    intent: Remove a statement from an item
    question: How do I remove a fact from a Wikidata item?
  phrasing_ops: 4
  slug: wikidata-statements-api
artifact_total: 83
collections:
- collection_type: postman
  name: Wikidata REST API & MediaWiki Descriptions API
  slug: postman-wikidata-descriptions-api
- collection_type: postman
  name: Wikidata REST API & MediaWiki Descriptions Items API
  slug: postman-wikidata-items-api
- collection_type: postman
  name: Wikidata REST API & MediaWiki Descriptions Labels API
  slug: postman-wikidata-labels-api
- collection_type: postman
  name: Wikidata REST API & MediaWiki Descriptions Properties API
  slug: postman-wikidata-properties-api
- collection_type: postman
  name: Wikidata REST API & MediaWiki Descriptions Statements API
  slug: postman-wikidata-statements-api
- collection_type: open
  name: Wikidata REST API & MediaWiki Descriptions API
  slug: open-wikidata-descriptions-api
- collection_type: open
  name: Wikidata REST API & MediaWiki Descriptions Items API
  slug: open-wikidata-items-api
- collection_type: open
  name: Wikidata REST API & MediaWiki Descriptions Labels API
  slug: open-wikidata-labels-api
- collection_type: open
  name: Wikidata REST API & MediaWiki API
  slug: open-wikidata-mediawiki
- collection_type: open
  name: Wikidata REST API & MediaWiki Descriptions Properties API
  slug: open-wikidata-properties-api
- collection_type: open
  name: Wikidata REST API & MediaWiki Descriptions Statements API
  slug: open-wikidata-statements-api
common:
- group: agent
  href: https://artifacts.apis.io/wikidata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/wikidata/rate-limits/wikidata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wikidata-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wikidata/rules/wikidata-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/wikidata-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/wikidata/rules/wikidata-rules.yml
  title: ''
  type: Spectral
  url: rules/wikidata-rules.yml
- group: design
  href: https://artifacts.apis.io/wikidata/rules/wikidata-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/wikidata-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/wikidata/json-ld/wikidata-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wikidata-context.jsonld
- group: design
  href: https://artifacts.apis.io/wikidata/vocabulary/wikidata-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wikidata-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wikidata/data-model/wikidata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wikidata-data-model.yml
- group: design
  href: https://artifacts.apis.io/wikidata/errors/wikidata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wikidata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wikidata/conformance/wikidata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wikidata-conformance.yml
- group: other
  href: https://artifacts.apis.io/wikidata/overlays/wikidata-descriptions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wikidata-descriptions-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/wikidata/well-known/wikidata-wikitech-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wikidata-wikitech-security.txt
- group: auth
  href: https://artifacts.apis.io/wikidata/well-known/wikidata-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wikidata-security.txt
- group: auth
  href: https://artifacts.apis.io/wikidata/well-known/wikidata-foundation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wikidata-foundation-security.txt
- group: agent
  href: https://artifacts.apis.io/wikidata/well-known/wikidata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wikidata-well-known.yml
- group: other
  href: https://artifacts.apis.io/wikidata/hosts/wikidata-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wikidata-hosts.yml
- group: build
  href: https://artifacts.apis.io/wikidata/integrations/wikidata-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/wikidata-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/wikidata/packages/wikidata-packages.yml
  title: ''
  type: Packages
  url: packages/wikidata-packages.yml
- group: other
  href: https://artifacts.apis.io/wikidata/capabilities/wikidata-capability-edges.yml
  title: Wikidata Business Capability Map
  type: CapabilityMap
  url: capabilities/wikidata-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/wikidata/plans/wikidata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wikidata-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/wikidata/finops/wikidata-finops.yml
  title: ''
  type: FinOps
  url: finops/wikidata-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/wikimedia/mediawiki/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/wikimedia/mediawiki/blob/master/SECURITY
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/wikimedia/mediawiki/blob/master/CODE_OF_CONDUCT.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/wikidata/overview
- group: agent
  href: https://artifacts.apis.io/wikidata/agentic-access/wikidata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wikidata-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wikidata/security/wikidata-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wikidata-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wikidata/security/wikidata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wikidata-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wikidata/authentication/wikidata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wikidata-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wikidata/scopes/wikidata-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wikidata-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.wikidata.org/
- group: start
  title: ''
  type: Portal
  url: https://www.wikidata.org/wiki/Wikidata:Data_access
- group: docs
  title: ''
  type: Documentation
  url: https://www.wikidata.org/wiki/Wikidata:Data_access
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wikimedia
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/wikimedia/mediawiki
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foundation.wikimedia.org/wiki/Terms_of_Use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foundation.wikimedia.org/wiki/Privacy_policy
- group: operate
  title: ''
  type: Support
  url: https://www.wikidata.org/wiki/Wikidata:Contact_the_development_team
- group: company
  title: ''
  type: Blog
  url: https://blog.wikimedia.org/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.wikimediastatus.net/
- group: operate
  title: ''
  type: RateLimits
  url: https://www.mediawiki.org/wiki/API:Etiquette
- group: auth
  title: ''
  type: Authentication
  url: https://www.mediawiki.org/wiki/OAuth/For_Developers
- group: commercial
  href: https://artifacts.apis.io/wikidata/terms/wikidata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wikidata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wikidata/privacy/wikidata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wikidata-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/wikidata/ai-preferences/wikidata-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wikidata-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wikidata/data-license/wikidata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wikidata-data-license.yml
created: '2025-01-01'
description: Wikidata is a free, collaborative, multilingual knowledge graph hosted by the Wikimedia Foundation. It provides structured linked data for Wikipedia and other Wikimedia projects, as well as a public platform for anyone to read and edit. Wikidata exposes several APIs including a Wikibase REST API for entity read/write operations, the MediaWiki Action API for batch entity retrieval and editing, a SPARQL endpoint for complex graph queries, Linked Data URIs for individual entity access in multiple RDF formats, a real-time Server-Sent Events stream for change monitoring, and full database dumps for bulk data processing.
examples:
- key_count: 2
  name: Wikidata Data  Value Example
  slug: wikidata-data--value-example
- key_count: 10
  name: Wikidata Entity Example
  slug: wikidata-entity-example
- key_count: 6
  name: Wikidata Item  Create Example
  slug: wikidata-item--create-example
- key_count: 7
  name: Wikidata Item Example
  slug: wikidata-item-example
- key_count: 4
  name: Wikidata Patch  Request Example
  slug: wikidata-patch--request-example
- key_count: 5
  name: Wikidata Property Example
  slug: wikidata-property-example
- key_count: 3
  name: Wikidata Sitelink Example
  slug: wikidata-sitelink-example
- key_count: 6
  name: Wikidata Statement  Create Example
  slug: wikidata-statement--create-example
- key_count: 6
  name: Wikidata Statement Example
  slug: wikidata-statement-example
features:
- description: All entities support labels, descriptions, and aliases in hundreds of languages via BCP 47 language codes.
  name: Multilingual Support
- description: Every claim is modeled as a statement with property, value, rank, qualifiers, and references for full provenance.
  name: Structured Statements
- description: All Wikidata content is released under CC0 1.0 Universal (Public Domain) — no attribution required.
  name: Open License
- description: Complex multi-hop queries over 100M+ entities via SPARQL 1.1 at query.wikidata.org with GeoSPARQL and time extensions.
  name: SPARQL Graph Queries
- description: Server-Sent Events at stream.wikimedia.org deliver real-time change notifications for Wikidata edits.
  name: Real-Time Event Streaming
- description: Entities available as JSON, JSON-LD, RDF/XML, Turtle, and N-Triples via content negotiation on Linked Data URIs.
  name: Multiple Serialization Formats
- description: Wikidata is an instance of Wikibase; federated SPARQL queries can cross Wikibase instances including Wikimedia Commons.
  name: Wikibase Federation
- description: Full JSON and RDF/TTL database dumps refreshed weekly at dumps.wikimedia.org for local bulk processing.
  name: Database Dumps
finops:
- has_sources: true
  method: generated
  name: Wikidata Finops
  primary_unit: ''
  service_category: Open Knowledge Graph
  slug: wikidata-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wikidata.png
integrations:
- description: Wikidata powers structured data for all Wikipedia language editions via Lua modules and infobox templates.
  name: Wikipedia
- description: Media files on Wikimedia Commons are described using Wikidata items via structured data on Commons.
  name: Wikimedia Commons
- description: OSM features are linked to Wikidata via the wikidata=* tag, enabling geographic entity cross-referencing.
  name: OpenStreetMap
- description: Scholia is a Wikidata-based scholarly profile service that visualizes publications, authors, and institutions.
  name: Scholia
- description: Reasonator renders human-readable pages for Wikidata items, integrating maps, timelines, and media.
  name: Reasonator
- description: Mix'n'match links Wikidata items to external databases (VIAF, ORCID, GND, etc.) for authority control.
  name: Mix'n'match
- description: OpenRefine has a Wikidata reconciliation service and can batch-upload tabular data as Wikidata statements.
  name: OpenRefine
json_schemas:
- name: DataValue
  property_count: 2
  slug: wikidata-data--value
- name: Wikidata Entity
  property_count: 10
  slug: wikidata-entity
- name: ItemCreate
  property_count: 6
  slug: wikidata-item--create
- name: Item
  property_count: 7
  slug: wikidata-item
- name: PatchRequest
  property_count: 4
  slug: wikidata-patch--request
- name: Property
  property_count: 5
  slug: wikidata-property
- name: Sitelink
  property_count: 3
  slug: wikidata-sitelink
- name: StatementCreate
  property_count: 6
  slug: wikidata-statement--create
- name: Statement
  property_count: 6
  slug: wikidata-statement
json_structures:
- name: Wikidata Data  Value Structure
  property_count: 2
  slug: wikidata-data--value-structure
- name: Wikidata Entity Structure
  property_count: 10
  slug: wikidata-entity-structure
- name: Wikidata Item  Create Structure
  property_count: 6
  slug: wikidata-item--create-structure
- name: Wikidata Item Structure
  property_count: 7
  slug: wikidata-item-structure
- name: Wikidata Patch  Request Structure
  property_count: 4
  slug: wikidata-patch--request-structure
- name: Wikidata Property Structure
  property_count: 5
  slug: wikidata-property-structure
- name: Wikidata Sitelink Structure
  property_count: 3
  slug: wikidata-sitelink-structure
- name: Wikidata Statement  Create Structure
  property_count: 6
  slug: wikidata-statement--create-structure
- name: Wikidata Statement Structure
  property_count: 6
  slug: wikidata-statement-structure
jsonld:
- class_count: 10
  name: Wikidata Context
  property_count: 27
  slug: wikidata-context
layout: provider
modified: '2026-05-19'
name: Wikidata
nav: Providers
network: true
overview: 'Wikidata publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Descriptions API, Items API, Labels API, and 6 more. Tagged areas include Knowledge Graph, Linked Data, Open Data, Semantic Web, and SPARQL.


  The Wikidata catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Wikidata''s developer surface includes authentication, developer portal, documentation, support, engineering blog, and 41 more developer resources.'
plans:
- name: Wikidata Plans Pricing
  plan_count: 2
  slug: wikidata-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 4
  name: Wikidata Rate Limits
  slug: wikidata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Wikidata — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: wikidata-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Wikidata API Rules
  rule_count: 69
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 2
  slug: wikidata-rules
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Wikidata API Rules
  rule_count: 37
  severity_counts:
    error: 12
    hint: 0
    info: 5
    warn: 20
  slug: wikidata-spectral-rules
scopes:
- name: Wikidata Scopes
  scope_count: 2
  slug: wikidata-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.53
      facet: regulatory
      mean: 13.3
      score: 43.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.91
  coverage:
    artifact_dirs: 43
    catalog_earned: 62.9
    catalog_earned_first_party: 0.0
    catalog_gap: 52.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 72.4
    developer_ergonomics: 63.4
    discoverability: 76.8
    operational_transparency: 35.7
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 43.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wikidata/wikidata-2026-06-20T201453.png
security:
- kind: authentication
  name: Wikidata Authentication
  slug: wikidata-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Wikidata Domain Security
  slug: wikidata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wikidata Vulnerability Disclosure
  slug: wikidata-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: wikidata-add-get-statement
  slug: wikidata-add-get-statement
  url: https://artifacts.apis.io/wikidata/skills/wikidata-add-get-statement.md
- name: wikidata-item-management
  slug: wikidata-item-management
  url: https://artifacts.apis.io/wikidata/skills/wikidata-item-management.md
slug: wikidata
tags:
- Knowledge Graph
- Linked Data
- Open Data
- Semantic Web
- SPARQL
- Wikipedia
use_cases:
- description: Enrich private datasets with structured Wikidata facts — entities, dates, relationships — via item and SPARQL queries.
  name: Knowledge Graph Augmentation
- description: Retrieve canonical statements with references to verify biographical, geographic, or scientific claims in text.
  name: Fact-Checking and Verification
- description: Power Wikipedia infoboxes and sister-project templates with live Wikidata entity data via the MediaWiki Action API.
  name: Wikipedia Infobox Data
- description: Resolve named entities from natural language to Wikidata Q-IDs using wbsearchentities and SPARQL label lookups.
  name: NLP Entity Linking
- description: Build ontology-aware search systems using Wikidata's P31 (instance of) and P279 (subclass of) property hierarchies.
  name: Semantic Search
- description: Track real-time edits to Wikidata entities relevant to a domain using the SSE event stream.
  name: Change Monitoring
- description: Publish organizational data as Linked Open Data by aligning custom schemas to Wikidata properties and Q-IDs.
  name: Linked Open Data Publishing
website: https://www.wikidata.org/
---
