---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Semantic Scholar Agentic Access
  operation_count: 20
  slug: semantic-scholar-agentic-access
  summary_line: 20 operations · 1 acting
api_count: 3
apis:
- baseURL: https://api.semanticscholar.org/graph/v1
  baseurl_source: declared
  description: The Author Data API from Semantic Scholar — 4 operation(s) for author data.
  name: Semantic Scholar Author Data API
  phrasing_intents:
  - id: post_graph_get_authors
    intent: Look up several authors by ID
    question: How do I fetch h-index and citation count for a list of authors at once?
  - id: get_graph_get_author_search
    intent: Search authors by name
    question: How do I find a researcher named Adam Smith in the academic graph?
  - id: get_graph_get_author
    intent: Get one author's profile
    question: What is the h-index and citation count of a specific researcher?
  - id: get_graph_get_author_papers
    intent: List an author's papers
    question: Which papers has a given researcher published?
  phrasing_ops: 4
  slug: semantic-scholar-author-data-api
- baseURL: https://api.semanticscholar.org/datasets/v1
  baseurl_source: contract
  description: The Incremental Updates API from Semantic Scholar — 1 operation(s) for incremental updates.
  name: Semantic Scholar Incremental Updates API
  phrasing_intents:
  - id: get_diff
    intent: Download incremental diffs between S2AG releases
    question: How do I get the incremental changes needed to update a dataset from one release to another?
  phrasing_ops: 1
  slug: semantic-scholar-incremental-updates-api
- baseURL: https://api.semanticscholar.org/graph/v1
  baseurl_source: declared
  description: The Paper Data API from Semantic Scholar — 9 operation(s) for paper data.
  name: Semantic Scholar Paper Data API
  phrasing_intents:
  - id: get_graph_get_paper_autocomplete
    intent: Suggest paper titles as you type
    question: How do I get autocomplete suggestions for a paper title?
  - id: post_graph_get_papers
    intent: Get details for many papers at once
    question: Can I fetch full details for a batch of paper IDs in one call?
  - id: get_graph_paper_relevance_search
    intent: Search papers by keyword
    question: How do I find papers about a given topic?
  - id: get_graph_paper_bulk_search
    intent: Bulk fetch papers by text query
    question: Can I fetch up to 1,000 papers matching a text query in one call?
  - id: get_graph_paper_title_search
    intent: Find a paper by closest title match
    question: How do I find a paper when I only have its title?
  - id: get_graph_get_paper
    intent: Get full details about one paper
    question: How do I get the full details of a single paper?
  - id: get_graph_get_paper_authors
    intent: Get the authors of a paper
    question: Who are the authors of a given paper?
  - id: get_graph_get_paper_citations
    intent: Get papers that cite a given paper
    question: Which papers cite a particular paper?
  phrasing_ops: 9
  slug: semantic-scholar-paper-data-api
- baseURL: https://api.semanticscholar.org/recommendations/v1
  baseurl_source: contract
  description: The Paper Recommendations API from Semantic Scholar — 2 operation(s) for paper recommendations.
  name: Semantic Scholar Paper Recommendations API
  phrasing_intents:
  - id: post_papers
    intent: Recommend papers from example papers
    question: Can I get paper recommendations based on a list of positive and negative example papers?
  - id: get_papers_for_paper
    intent: Recommend papers for one example paper
    question: Can I get recommended papers for a single example paper?
  phrasing_ops: 2
  slug: semantic-scholar-paper-recommendations-api
- baseURL: https://api.semanticscholar.org/datasets/v1
  baseurl_source: contract
  conformant_ops: 0
  description: The Release Data API from Semantic Scholar — 3 operation(s) for release data.
  name: Semantic Scholar Release Data API
  phrasing_intents:
  - id: get_releases
    intent: List S2AG data releases
    question: Which Semantic Scholar Academic Graph data releases are available?
  - id: get_release
    intent: List datasets in a release
    question: What datasets are in a particular S2AG release?
  - id: get_dataset
    intent: Get download links for a dataset
    question: How do I download a partitioned S2AG dataset?
  phrasing_ops: 3
  slug: semantic-scholar-release-data-api
- baseURL: https://api.semanticscholar.org/graph/v1
  baseurl_source: declared
  description: The Snippet Text API from Semantic Scholar — 1 operation(s) for snippet text.
  name: Semantic Scholar Snippet Text API
  phrasing_intents:
  - id: get_snippet_search
    intent: Search text snippets from papers
    question: Can I find the most relevant snippet of a paper that matches my query?
  phrasing_ops: 1
  slug: semantic-scholar-snippet-text-api
artifact_total: 41
collections:
- collection_type: open
  name: Academic Graph Author Data API
  slug: open-semantic-scholar-author-data-api
- collection_type: open
  name: Academic Graph Author Data Incremental Updates API
  slug: open-semantic-scholar-incremental-updates-api
- collection_type: open
  name: Academic Graph Author Data Paper Data API
  slug: open-semantic-scholar-paper-data-api
- collection_type: open
  name: Academic Graph Author Data Paper Recommendations API
  slug: open-semantic-scholar-paper-recommendations-api
- collection_type: open
  name: Academic Graph Author Data Release Data API
  slug: open-semantic-scholar-release-data-api
- collection_type: open
  name: Academic Graph Author Data Snippet Text API
  slug: open-semantic-scholar-snippet-text-api
common:
- group: design
  href: https://artifacts.apis.io/semantic-scholar/rules/semantic-scholar-rules.yml
  title: ''
  type: Spectral
  url: rules/semantic-scholar-rules.yml
- group: design
  href: https://artifacts.apis.io/semantic-scholar/rules/semantic-scholar-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/semantic-scholar-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/semantic-scholar/json-ld/semantic-scholar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/semantic-scholar-context.jsonld
- group: design
  href: https://artifacts.apis.io/semantic-scholar/vocabulary/semantic-scholar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/semantic-scholar-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/semantic-scholar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/semantic-scholar/data-model/semantic-scholar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/semantic-scholar-data-model.yml
- group: auth
  href: https://artifacts.apis.io/semantic-scholar/security/semantic-scholar-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/semantic-scholar-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/semantic-scholar/errors/semantic-scholar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/semantic-scholar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/semantic-scholar/conformance/semantic-scholar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/semantic-scholar-conformance.yml
- group: other
  href: https://artifacts.apis.io/semantic-scholar/overlays/semantic-scholar-author-data-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/semantic-scholar-author-data-api-phrasing-overlay.yaml
- group: build
  href: https://artifacts.apis.io/semantic-scholar/mcp/semantic-scholar-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/semantic-scholar-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/semantic-scholar/mcp/semantic-scholar-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/semantic-scholar-mcp.yml
- group: auth
  href: https://artifacts.apis.io/semantic-scholar/well-known/semantic-scholar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/semantic-scholar-security.txt
- group: agent
  href: https://artifacts.apis.io/semantic-scholar/well-known/semantic-scholar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/semantic-scholar-well-known.yml
- group: other
  href: https://artifacts.apis.io/semantic-scholar/hosts/semantic-scholar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/semantic-scholar-hosts.yml
- group: build
  href: https://artifacts.apis.io/semantic-scholar/integrations/semantic-scholar-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/semantic-scholar-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/semantic-scholar/vendors/semantic-scholar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/semantic-scholar-vendors.yml
- group: build
  href: https://artifacts.apis.io/semantic-scholar/packages/semantic-scholar-packages.yml
  title: ''
  type: SDKs
  url: packages/semantic-scholar-packages.yml
- group: build
  href: https://artifacts.apis.io/semantic-scholar/packages/semantic-scholar-packages.yml
  title: ''
  type: Packages
  url: packages/semantic-scholar-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.semanticscholar.org/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.semanticscholar.org/product/release-notes
- group: other
  href: https://artifacts.apis.io/semantic-scholar/capabilities/semantic-scholar-capability-edges.yml
  title: Semantic Scholar Business Capability Map
  type: CapabilityMap
  url: capabilities/semantic-scholar-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/allenai/s2-folks/issues
- group: agent
  href: https://artifacts.apis.io/semantic-scholar/agentic-access/semantic-scholar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/semantic-scholar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/semantic-scholar/security/semantic-scholar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/semantic-scholar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/semantic-scholar/security/semantic-scholar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/semantic-scholar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.semanticscholar.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.semanticscholar.org/product/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/allenai
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/allenai/s2-folks
- group: company
  title: ''
  type: Blog
  url: https://medium.com/ai2-blog/semantic-scholar/home
- group: operate
  title: ''
  type: StatusPage
  url: https://status.api.semanticscholar.org/
- group: other
  title: ''
  type: X
  url: https://twitter.com/SemanticScholar
- group: commercial
  title: ''
  type: Pricing
  url: https://www.semanticscholar.org/product/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.semanticscholar.org/product/api/license
- group: learn
  title: ''
  type: Tutorial
  url: https://www.semanticscholar.org/product/api/tutorial
- group: commercial
  href: https://artifacts.apis.io/semantic-scholar/plans/semantic-scholar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/semantic-scholar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/semantic-scholar/rate-limits/semantic-scholar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/semantic-scholar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/semantic-scholar/finops/semantic-scholar-finops.yml
  title: ''
  type: FinOps
  url: finops/semantic-scholar-finops.yml
- group: commercial
  href: https://artifacts.apis.io/semantic-scholar/terms/semantic-scholar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/semantic-scholar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/semantic-scholar/eligibility/semantic-scholar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/semantic-scholar-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/semantic-scholar/data-license/semantic-scholar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/semantic-scholar-data-license.yml
created: '2026-06-12'
description: 'Semantic Scholar is a free, AI-powered academic search engine developed by the Allen Institute for AI (AI2) that indexes over 214 million scholarly papers with 2.49 billion citations and 79 million authors. The platform provides a public REST API organized into three services: Academic Graph (papers, authors, citations, venues, and SPECTER2 embeddings), Recommendations (paper similarity and interest-based suggestions), and Datasets (bulk downloadable corpus snapshots updated monthly). API access is available without authentication at a shared rate limit, or with a free API key obtained via request for a dedicated 1 RPS allowance. Semantic Scholar supports AI agent integrations through multiple community-built MCP servers that expose its academic graph to LLM-based toolchains.'
examples:
- key_count: 2
  name: Semantic Scholar Datasets Releases Example
  slug: semantic-scholar-datasets-releases-example
- key_count: 2
  name: Semantic Scholar Paper Search Example
  slug: semantic-scholar-paper-search-example
- key_count: 2
  name: Semantic Scholar Recommendations Example
  slug: semantic-scholar-recommendations-example
finops:
- has_sources: false
  method: generated
  name: Semantic Scholar Finops
  primary_unit: ''
  service_category: ''
  slug: semantic-scholar-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/semantic-scholar.png
json_schemas:
- name: AuthorBatch
  property_count: 3
  slug: semantic-scholar-author-batch
- name: AuthorIdList
  property_count: 1
  slug: semantic-scholar-author-id-list
- name: AuthorPaperBatch
  property_count: 3
  slug: semantic-scholar-author-paper-batch
- name: AuthorSearchBatch
  property_count: 4
  slug: semantic-scholar-author-search-batch
- name: AuthorWithPapers
  property_count: 10
  slug: semantic-scholar-author-with-papers
- name: AuthorWithPapers
  property_count: 10
  slug: semantic-scholar-author
- name: CitationBatch
  property_count: 3
  slug: semantic-scholar-citation-batch
- name: Citation
  property_count: 5
  slug: semantic-scholar-citation
- name: Release Metadata
  property_count: 3
  slug: semantic-scholar-dataset-release
- name: FullPaper
  property_count: 26
  slug: semantic-scholar-full-paper
- name: PaperBulkSearchBatch
  property_count: 3
  slug: semantic-scholar-paper-bulk-search-batch
- name: PaperRelevanceSearchBatch
  property_count: 4
  slug: semantic-scholar-paper-relevance-search-batch
- name: FullPaper
  property_count: 26
  slug: semantic-scholar-paper
- name: ReferenceBatch
  property_count: 3
  slug: semantic-scholar-reference-batch
- name: SnippetMatch
  property_count: 2
  slug: semantic-scholar-snippet-match
jsonld:
- class_count: 0
  name: Semantic Scholar Context
  property_count: 40
  slug: semantic-scholar-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.semanticscholar.org over HTTP; 8 tools listed.
  name: Semantic Scholar MCP Server
  slug: semantic-scholar
modified: '2026-06-12'
name: Semantic Scholar
nav: Providers
network: true
overview: 'Semantic Scholar publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Author Data API, Incremental Updates API, Paper Data API, and 3 more. Tagged areas include Academic, Research, Paper, Citations, and Authors.


  The Semantic Scholar catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Semantic Scholar''s developer surface includes changelog, documentation, engineering blog, pricing, tutorials, and 37 more developer resources.'
plans:
- name: Semantic Scholar Plans Pricing
  plan_count: 3
  slug: semantic-scholar-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: Semantic Scholar Rate Limits
  slug: semantic-scholar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Semantic Scholar — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: semantic-scholar-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Semantic Scholar API Rules
  rule_count: 40
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 4
  slug: semantic-scholar-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 18.4
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.29
  coverage:
    artifact_dirs: 34
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 64.9
    developer_ergonomics: 20.3
    discoverability: 83.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/semantic-scholar/semantic-scholar-2026-06-20T193645.png
security:
- kind: domain-security
  name: Semantic Scholar Domain Security
  slug: semantic-scholar-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Semantic Scholar Vulnerability Disclosure
  slug: semantic-scholar-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: semantic-scholar-paper-data-retrieval
  slug: semantic-scholar-paper-data-retrieval
  url: https://artifacts.apis.io/semantic-scholar/skills/semantic-scholar-paper-data-retrieval.md
slug: semantic-scholar
tags:
- Academic
- Research
- Paper
- Citations
- Authors
- Scientific Literature
- Artificial Intelligence
- Recommendations
- Research Data
- Open Access
website: https://www.semanticscholar.org
---
