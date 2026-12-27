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
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: IEEE Xplore Agentic Access
  operation_count: 1
  slug: ieee-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: REST endpoint for querying and retrieving metadata records and abstracts for more than 6 million documents in IEEE Xplore, including journals, conference proceedings, standards, books, and courses. Su
  name: IEEE Xplore Metadata Search API
  slug: ieee-xplore-metadata-search-api
- description: Batch metadata lookup endpoint that accepts up to 25 DOI (Digital Object Identifier) numbers per request and returns metadata records including abstracts for each resolved document. Useful for enrichi
  name: IEEE Xplore DOI API
  slug: ieee-xplore-doi-api
- description: 'Full-text retrieval endpoint for articles designated as IEEE Open Access or chargeable open content. Returns complete article text for documents that are freely available under open-access licensing. '
  name: IEEE Xplore Open Access API
  slug: ieee-xplore-open-access-api
- description: Full-text retrieval endpoint for chargeable IEEE articles accessible to institutional subscribers. Returns complete article content for documents covered under an organization's IEEE Xplore subscripti
  name: IEEE Xplore Full-Text Access API
  slug: ieee-xplore-full-text-access-api
- baseURL: https://ieeexploreapi.ieee.org/api/v1/search/articles
  baseurl_source: declared
  description: Query and retrieve metadata records and abstracts for IEEE documents
  name: IEEE Xplore Metadata Search API
  slug: ieee-metadata-search-api
artifact_total: 41
collections:
- collection_type: open
  name: IEEE Xplore Metadata Search API
  slug: open-ieee-metadata-search-api
common:
- group: agent
  href: https://artifacts.apis.io/ieee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ieeexplore.ieee.org/Xplorehelp/overview-of-ieee-xplore/terms-of-use
- group: design
  href: https://artifacts.apis.io/ieee/rules/ieee-rules.yml
  title: ''
  type: Spectral
  url: rules/ieee-rules.yml
- group: design
  href: https://artifacts.apis.io/ieee/json-ld/ieee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ieee-context.jsonld
- group: design
  href: https://artifacts.apis.io/ieee/vocabulary/ieee-xplore-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ieee-xplore-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ieee/vocabulary/ieee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ieee-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ieee/data-model/ieee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ieee-data-model.yml
- group: design
  href: https://artifacts.apis.io/ieee/errors/ieee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ieee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ieee/conformance/ieee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ieee-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ieee/llms/ieee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ieee-llms.txt
- group: agent
  href: https://artifacts.apis.io/ieee/well-known/ieee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ieee-well-known.yml
- group: other
  href: https://artifacts.apis.io/ieee/hosts/ieee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ieee-hosts.yml
- group: build
  href: https://artifacts.apis.io/ieee/integrations/ieee-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ieee-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ieee/vendors/ieee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ieee-vendors.yml
- group: build
  href: https://artifacts.apis.io/ieee/packages/ieee-packages.yml
  title: ''
  type: Packages
  url: packages/ieee-packages.yml
- group: agent
  href: https://artifacts.apis.io/ieee/agentic-access/ieee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ieee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ieee/security/ieee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ieee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ieee/authentication/ieee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ieee-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://ieeexplore.ieee.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ieee.org/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ieee.org/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ieee.org/getting_started
- group: other
  title: ''
  type: Registration
  url: https://developer.ieee.org/member/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ieee.org/security-privacy.html
- group: operate
  title: ''
  type: Support
  url: mailto:onlinesupport@ieee.org
- group: build
  title: Python 3 SDK
  type: SDKs
  url: https://developer.ieee.org/Python3_Software_Development_Kit
- group: build
  title: Java SDK
  type: SDKs
  url: https://developer.ieee.org/Java_Software_Development_Kit
- group: commercial
  href: https://artifacts.apis.io/ieee/plans/ieee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ieee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ieee/rate-limits/ieee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ieee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ieee/finops/ieee-finops.yml
  title: ''
  type: FinOps
  url: finops/ieee-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://spectrum.ieee.org/feeds/feed.rss
- group: other
  href: https://artifacts.apis.io/ieee/privacy/ieee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ieee-privacy-policy.yml
coverage:
  checked: '2026-12-10'
  detail: Developer portal provides HTML documentation but no machine‑readable contract
  evidence:
  - status: 404
    url: https://developer.ieee.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: IEEE Xplore is the authoritative technical library operated by the Institute of Electrical and Electronics Engineers (IEEE), providing access to over 6 million documents spanning engineering, computer science, electronics, and technology. The IEEE Xplore API suite exposes a REST-based Metadata Search API for querying and retrieving abstracts and metadata across the full corpus, a DOI API for resolving up to 25 DOIs per request, an Open Access API for full-text retrieval of freely available articles, and a Full-Text Access API for institutional subscribers. API access requires key-based registration through the IEEE Developer Portal.
examples:
- key_count: 3
  name: Boolean Search Example
  slug: boolean-search-example
- key_count: 2
  name: Doi Lookup Example
  slug: doi-lookup-example
- key_count: 2
  name: Metadata Search Example
  slug: metadata-search-example
features:
- description: Query and retrieve metadata and abstracts for 6M+ IEEE documents including journals, conferences, standards, and books.
  name: Metadata Search
- description: Full AND, OR, NOT Boolean operator support with fielded search across title, author, abstract, affiliation, and more.
  name: Boolean Search
- description: Resolve up to 25 DOIs per request to retrieve metadata and abstracts in a single call.
  name: DOI Batch Lookup
- description: Retrieve full article text for openly licensed IEEE publications without institutional subscription.
  name: Open Access Full Text
- description: Full article retrieval for subscribing institutions via auth-token-gated full-text API.
  name: Institutional Full Text
- description: Default JSON responses with optional XML output format for all API endpoints.
  name: JSON and XML Responses
- description: Navigate large result sets using start_record parameter with up to 200 results per request.
  name: Pagination
- description: Filter results by content_type (Journals, Conferences, Standards, Books, Courses), date range, and other facets.
  name: Content Filtering
- description: Interactive web-based query builder at developer.ieee.org/io-docs for API exploration with pre-loaded credentials.
  name: Dynamic Query Tool
- description: Official SDKs available in Python 3 and Java for rapid integration.
  name: Multi-Language SDKs
finops:
- has_sources: false
  method: generated
  name: IEEE Xplore Finops
  primary_unit: ''
  service_category: ''
  slug: ieee-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ieee.png
integrations:
- description: IEEE articles carry DOIs resolvable via the CrossRef and doi.org infrastructure.
  name: DOI Foundation / CrossRef
- description: IEEE Xplore metadata is indexed by major abstract and citation databases.
  name: Scopus and Web of Science
- description: IEEE publications surfaced via Semantic Scholar's open research graph.
  name: Semantic Scholar
- description: Author identifiers linked to IEEE contributor profiles.
  name: ORCID
- description: IEEE Xplore supports standard citation export formats compatible with reference managers.
  name: RIS / BibTeX Export
json_schemas:
- name: SearchResponse
  property_count: 3
  slug: ieee-search-response
jsonld:
- class_count: 4
  name: Ieee Context
  property_count: 43
  slug: ieee-context
- class_count: 0
  name: Ieee Xplore Api Context
  property_count: 0
  slug: ieee-xplore-api
layout: provider
modified: '2026-06-13'
name: IEEE Xplore
nav: Providers
network: true
overview: 'IEEE Xplore publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Metadata Search API, and 4 more. Tagged areas include Scholarly Publishing, Engineering, Computer Science, Standards, and Research.


  The IEEE Xplore catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  IEEE Xplore''s developer surface includes authentication, documentation, getting-started guide, support, engineering blog, and 27 more developer resources.'
plans:
- name: IEEE Xplore Plans Pricing
  plan_count: 2
  slug: ieee-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: IEEE Xplore Rate Limits
  slug: ieee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: IEEE Xplore API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: ieee-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 18.4
      score: 12.4
      weight: 0.15
    base: 43.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.32
  coverage:
    artifact_dirs: 32
    catalog_earned: 58.2
    catalog_earned_first_party: 0.0
    catalog_gap: 56.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 69.1
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ieee/ieee-2026-06-20T183213.png
security:
- kind: authentication
  name: IEEE Xplore Authentication
  slug: ieee-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: IEEE Xplore Domain Security
  slug: ieee-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ieee
tags:
- Scholarly Publishing
- Engineering
- Computer Science
- Standards
- Research
- Academic
- Technology
- Publishing
- Science
use_cases:
- description: Build search interfaces and recommendation engines over IEEE's 6M+ technical documents.
  name: Academic Research Discovery
- description: Enrich reference lists and bibliographic databases with IEEE metadata via DOI batch lookup.
  name: Citation Management
- description: Sync IEEE metadata into library catalogs, institutional repositories, and research management systems.
  name: Institutional Repository Integration
- description: Query and surface relevant IEEE standards for compliance documentation and engineering workflows.
  name: Standards Compliance Tooling
- description: Build retrieval-augmented generation pipelines over IEEE abstracts and metadata for domain-specific AI assistants.
  name: AI and RAG Applications
- description: Aggregate metadata to analyze publication trends, author networks, and citation patterns across IEEE disciplines.
  name: Publication Analytics
- description: Integrate full-text access APIs into reading platforms for institutional subscribers.
  name: Content Licensing Platforms
website: https://ieeexplore.ieee.org
---
