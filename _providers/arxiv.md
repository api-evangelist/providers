---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 23.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: arXiv Agentic Access
  operation_count: 3
  slug: arxiv-agentic-access
  summary_line: 3 operations
api_count: 2
apis:
- description: Daily RSS feeds of new arXiv submissions, organised by archive and subject category. Primarily intended for human consumption; the OAI-PMH and query APIs are recommended for machine integration.
  name: arXiv RSS Feeds
  slug: arxiv-rss-feeds
- description: 'Full-text and source bulk distribution channels: an Amazon S3 Requester-Pays bucket containing every arXiv PDF and source archive, plus a periodically refreshed Kaggle dataset of the complete metadata'
  name: arXiv Bulk Data
  slug: arxiv-bulk-data
- baseURL: https://oaipmh.arxiv.org/oai
  baseurl_source: declared
  description: OAI-PMH v2.0 verbs for metadata harvesting.
  name: arXiv OAI-PMH API
  phrasing_intents:
  - id: oaiVerb
    intent: Harvest arXiv metadata via OAI-PMH
    question: How do I harvest arXiv metadata in bulk?
  phrasing_ops: 1
  slug: arxiv-oai-pmh-api
- baseURL: https://export.arxiv.org/api/query
  baseurl_source: declared
  description: Search and retrieve article metadata from arXiv.
  name: arXiv Query API
  phrasing_intents:
  - id: queryArticles
    intent: Search arXiv articles
    question: How do I find papers on a given topic in arXiv?
  - id: queryArticlesPost
    intent: Search arXiv articles with a POST body
    question: Can I send a long arXiv search query in a POST body?
  phrasing_ops: 2
  slug: arxiv-query-api
artifact_total: 44
collections:
- collection_type: open
  name: arXiv OAI-PMH API
  slug: open-arxiv-oai-pmh-api
- collection_type: open
  name: arXiv OAI-PMH API
  slug: open-arxiv-oaipmh
- collection_type: open
  name: arXiv OAI-PMH Query API
  slug: open-arxiv-query-api
- collection_type: open
  name: arXiv Query API
  slug: open-arxiv-query
common:
- group: other
  href: https://artifacts.apis.io/arxiv/capabilities/arxiv-capability-edges.yml
  title: arXiv Business Capability Map
  type: CapabilityMap
  url: capabilities/arxiv-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/arXiv/arxiv-search/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/arXiv/arxiv-search/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/arXiv/.github/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/arXiv/.github/blob/master/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/arxiv/agentic-access/arxiv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arxiv-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/arxiv/security/arxiv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arxiv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arxiv.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://info.arxiv.org/help/api/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://info.arxiv.org/help/api/user-manual.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://info.arxiv.org/help/api/tou.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://info.arxiv.org/help/policies/privacy_policy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.arxiv.org/
- group: company
  title: ''
  type: Blog
  url: https://blog.arxiv.org/
- group: operate
  title: ''
  type: Support
  url: https://info.arxiv.org/help/contact.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arXiv
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/arXiv/arxiv-docs/commits/develop
- group: commercial
  href: https://artifacts.apis.io/arxiv/plans/arxiv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arxiv-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/arxiv/rate-limits/arxiv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arxiv-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/arxiv/rules/arxiv-rules.yml
  title: ''
  type: SpectralRules
  url: rules/arxiv-rules.yml
- group: design
  href: https://artifacts.apis.io/arxiv/vocabulary/arxiv-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arxiv-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/arxiv/json-ld/arxiv-context.jsonld
  title: arXiv JSON-LD Context
  type: JSONLD
  url: json-ld/arxiv-context.jsonld
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  title: arXiv MCP Server (blazickjp)
  type: Tools
  url: https://github.com/blazickjp/arxiv-mcp-server
- group: build
  title: arXiv MCP (shoumikdc)
  type: Tools
  url: https://github.com/shoumikdc/arXiv-mcp
- group: build
  title: arXiv MCP (Tejas242)
  type: Tools
  url: https://github.com/Tejas242/arxiv-mcp
- group: build
  title: arXiv MCP Server in Java (glaforge)
  type: Tools
  url: https://github.com/glaforge/arxiv-mcp-server
- group: build
  title: arXiv MCP (kelvingao)
  type: Tools
  url: https://github.com/kelvingao/arxiv-mcp
- group: build
  title: arxiv Python wrapper (lukasschwab/arxiv.py)
  type: SDKs
  url: https://pypi.org/project/arxiv/
- group: build
  title: arxivpy Python client (titipata/arxivpy)
  type: SDKs
  url: https://github.com/titipata/arxivpy
- group: build
  title: arxiv-search (Search UI and APIs)
  type: GitHubRepository
  url: https://github.com/arXiv/arxiv-search
- group: build
  title: oaipmh (OAI-PMH service)
  type: GitHubRepository
  url: https://github.com/arXiv/oaipmh
- group: build
  title: arxiv-feed (Atom and RSS service)
  type: GitHubRepository
  url: https://github.com/arXiv/arxiv-feed
- group: build
  title: arxiv-canonical (JSON schema for arXiv metadata)
  type: GitHubRepository
  url: https://github.com/arXiv/arxiv-canonical
- group: commercial
  href: https://artifacts.apis.io/arxiv/terms/arxiv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arxiv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arxiv/privacy/arxiv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arxiv-privacy-policy.yml
created: '2026-05-28'
description: 'arXiv is the open-access e-print repository operated by Cornell Tech, hosting more than two million preprints across physics, mathematics, computer science, quantitative biology, quantitative finance, statistics, electrical engineering, and economics. arXiv exposes two principal programmatic interfaces: a REST Query API that returns Atom 1.0 XML and an OAI-PMH v2.0 endpoint for bulk metadata harvesting, plus daily RSS feeds and Amazon S3 / Kaggle distributions for full-text corpora.'
examples:
- key_count: 2
  name: arXiv Oaipmh Listrecords Example
  slug: arxiv-oaipmh-listrecords-example
- key_count: 2
  name: arXiv Query Articles Example
  slug: arxiv-query-articles-example
features:
- description: Targeted search across title, author, abstract, comment, journal reference, category, report number, and ID.
  name: Field-Prefix Search
- description: AND, OR, and ANDNOT operators with phrase grouping and parentheses.
  name: Boolean Query Composition
- description: submittedDate and lastUpdatedDate ranges in UTC.
  name: Date-Range Filtering
- description: Sort by relevance, lastUpdatedDate, or submittedDate, ascending or descending.
  name: Sort Control
- description: Fetch metadata for an explicit comma-separated list of arXiv IDs.
  name: ID-Lookup Mode
- description: Industry-standard metadata harvesting with resumption tokens and incremental from-date queries.
  name: OAI-PMH Bulk Harvest
- description: oai_dc, arXiv, and arXivRaw exposed via OAI-PMH.
  name: Three Metadata Formats
- description: Amazon S3 Requester-Pays buckets and periodic Kaggle dataset.
  name: Bulk Full-Text
- description: arXiv operates its services from a public GitHub organization (arXiv) with 50+ active repositories.
  name: Open Source Stack
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arxiv.png
integrations:
- description: Citation graph and paper-similarity overlay used by community tooling.
  name: Semantic Scholar
- description: Cross-references and bibliography overlay used in arXiv-bib-overlay.
  name: NASA ADS
- description: Articles surface DOIs once a publisher version of record exists.
  name: DOI / CrossRef
- description: Bulk PDF and source distribution through Requester-Pays buckets.
  name: Amazon S3
- description: Periodically refreshed full metadata dataset.
  name: Kaggle
- description: Multiple community MCP servers expose arXiv search to AI assistants.
  name: Model Context Protocol
json_schemas:
- name: Article
  property_count: 14
  slug: arxiv-article
json_structures:
- name: arXiv Article Structure
  property_count: 14
  slug: arxiv-article-structure
jsonld:
- class_count: 15
  name: Arxiv Context
  property_count: 3
  slug: arxiv-context
layout: provider
modified: '2026-05-29'
name: arXiv
nav: Providers
network: true
overview: 'arXiv publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including OAI-PMH API, Query API, and 2 more. Tagged areas include Scholarly Publishing, Preprints, Open Access, Research, and Open Source.


  The arXiv catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  arXiv''s developer surface includes documentation, engineering blog, support, changelog, tooling, and 31 more developer resources.'
plans:
- name: arXiv Plans Pricing
  plan_count: 1
  slug: arxiv-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: arXiv Rate Limits
  slug: arxiv-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: arXiv — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: arxiv-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 75
  extends:
  - spectral:oas
  - spectral:asyncapi
  name: arXiv API Rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 3
  slug: arxiv-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 18.4
      score: 13.1
      weight: 0.15
    base: 46.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.02
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.4
    catalog_earned_first_party: 0.0
    catalog_gap: 53.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 27.3
    contract_quality: 65.6
    developer_ergonomics: 51.2
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/arxiv/arxiv-2026-06-20T172448.png
security:
- kind: domain-security
  name: arXiv Domain Security
  slug: arxiv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arxiv
solutions:
- description: Programmatic search and metadata retrieval.
  name: Query API
- description: Bulk metadata sync for downstream indexes.
  name: OAI-PMH Harvest
- description: Daily new-submission feeds per archive or subject.
  name: RSS Feeds
- description: S3 and Kaggle distributions for corpus-scale work.
  name: Bulk Full-Text
tags:
- Scholarly Publishing
- Preprints
- Open Access
- Research
- Open Source
- Public APIs
- Research Data
- OAI-PMH
- Research Repository
- Science
use_cases:
- description: Build search and recommendation interfaces over the arXiv corpus.
  name: Research Discovery Tools
- description: Pull metadata, DOIs, and journal references for reference managers.
  name: Citation And Bibliographic Apps
- description: Build domain corpora for retrieval-augmented generation across scientific literature.
  name: AI Training And RAG
- description: Schedule incremental harvests and notify users of new submissions in a category.
  name: Topic Watching And Alerts
- description: Aggregate metadata to study research trends, author networks, and category growth.
  name: Bibliometrics And Trend Analysis
- description: Embed arXiv search into LaTeX editors, IDEs, note-taking tools, and chat assistants via MCP.
  name: Academic Workflow Integration
website: https://arxiv.org
---
