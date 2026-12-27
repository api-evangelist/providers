---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Lucene provides a comprehensive Java API for full-text indexing, searching, faceting, hit highlighting, spatial search, vector nearest-neighbor search, and text analysis with support for custom analyz
  name: Apache Lucene
  slug: apache-lucene
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/apache-lucene/llms/apache-lucene-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apache-lucene-llms.txt
- group: auth
  href: https://artifacts.apis.io/apache-lucene/well-known/apache-lucene-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apache-lucene-security.txt
- group: auth
  href: https://artifacts.apis.io/apache-lucene/well-known/apache-lucene-apache-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apache-lucene-apache-security.txt
- group: agent
  href: https://artifacts.apis.io/apache-lucene/well-known/apache-lucene-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apache-lucene-well-known.yml
- group: other
  href: https://artifacts.apis.io/apache-lucene/hosts/apache-lucene-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apache-lucene-hosts.yml
- group: other
  href: https://artifacts.apis.io/apache-lucene/vendors/apache-lucene-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apache-lucene-vendors.yml
- group: build
  href: https://artifacts.apis.io/apache-lucene/packages/apache-lucene-packages.yml
  title: ''
  type: Packages
  url: packages/apache-lucene-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apache.org/
- group: auth
  title: ''
  type: Security
  url: https://www.apache.org/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.apache.org/policies/privacy-policy-public.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.apache.org/press/
- group: other
  title: ''
  type: Leadership
  url: https://www.apache.org/foundation/leadership
- group: commercial
  href: https://artifacts.apis.io/apache-lucene/plans/apache-lucene-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-lucene-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-lucene/rate-limits/apache-lucene-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-lucene-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-lucene/finops/apache-lucene-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-lucene-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apache/lucene/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/lucene/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/lucene/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-lucene/security/apache-lucene-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-lucene-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-lucene/security/apache-lucene-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-lucene-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://lucene.apache.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/lucene
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/lucenenet
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/lucene/issues
- group: company
  title: ''
  type: Blog
  url: https://lucene.apache.org/news.html
- group: other
  title: ''
  type: MailingList
  url: https://lists.apache.org/list.html?dev@lucene.apache.org
- group: operate
  title: ''
  type: Slack
  url: https://the-asf.slack.com/messages/CE70MDPMF
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/LICENSE-2.0
coverage:
  checked: '2026-12-06'
  detail: Provider's documentation is public but no machine-readable spec was discovered.
  evidence:
  - status: 200
    url: https://lists.apache.org/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-16'
description: Apache Lucene is a high-performance, full-featured text search engine library written entirely in Java. It provides indexing and search technology, as well as spellchecking, hit highlighting, faceting, vector similarity search, and advanced analysis and tokenization capabilities. Lucene is the foundation for many popular search applications including Apache Solr.
features:
- description: High-performance full-text indexing with over 800GB/hour throughput on modern hardware with minimal RAM requirements.
  name: Full-Text Indexing
- description: Native support for approximate and exact k-nearest-neighbor vector similarity search alongside traditional keyword search.
  name: Vector Nearest-Neighbor Search
- description: Supports phrase queries, wildcard, proximity, range, fuzzy, and fielded queries with pluggable query parsers.
  name: Advanced Query Types
- description: Built-in faceted search and result grouping capabilities for navigation and aggregation.
  name: Faceting and Grouping
- description: Highlights search keywords in result snippets using the Highlighter and UnifiedHighlighter modules.
  name: Hit Highlighting
- description: Auto-suggest and spell-checking support via the Suggest module with multiple suggester implementations.
  name: Spell Checking and Suggestions
- description: Extensive analyzer ecosystem supporting dozens of languages including ICU, Kuromoji (Japanese), Nori (Korean), OpenNLP, and more.
  name: Pluggable Analyzers
- description: Supports Vector Space Model, Okapi BM25, and custom pluggable similarity implementations.
  name: Pluggable Ranking Models
- description: Geospatial search capabilities via the Spatial and Spatial3D modules.
  name: Spatial Search
- description: Index replication support via the Replicator module for leader-follower architectures.
  name: Replication Support
finops:
- has_sources: false
  method: generated
  name: Apache Lucene Finops
  primary_unit: request
  service_category: API
  slug: apache-lucene-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-lucene.png
integrations:
- description: Apache Solr is built on top of Lucene and adds distributed search, REST API, and enterprise features.
  name: Apache Solr
- description: Elasticsearch and OpenSearch use Lucene as their underlying search engine.
  name: Elasticsearch/OpenSearch
- description: Lucene integrates with Hadoop for large-scale distributed indexing pipelines.
  name: Apache Hadoop
- description: Apache Tika extracts text from thousands of file formats for indexing into Lucene.
  name: Apache Tika
- description: OpenNLP provides NLP analysis capabilities integrated through Lucene analyzers.
  name: Apache OpenNLP
- description: Apache Nutch is a web crawler that stores and indexes content via Lucene.
  name: Apache Nutch
- description: Official .NET port of Apache Lucene, maintained in the apache/lucenenet repository.
  name: Lucene.NET
layout: provider
modified: '2026-04-19'
name: Apache Lucene
nav: Providers
network: true
overview: 'Apache Lucene is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Full-Text Search, Indexing, Java, Search, and Text Analysis.


  Apache Lucene''s developer surface includes developer portal, engineering blog, and 29 more developer resources.'
plans:
- name: Apache Lucene Plans Pricing
  plan_count: 3
  slug: apache-lucene-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Apache Lucene Rate Limits
  slug: apache-lucene-rate-limits
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    - against: base
      contribution: 7.21
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 27.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.28
  coverage:
    artifact_dirs: 16
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 78.6
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 100.0
  previous_composite: 36.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-lucene/apache-lucene-2026-06-20T172117.png
security:
- kind: domain-security
  name: Apache Lucene Domain Security
  slug: apache-lucene-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Lucene Vulnerability Disclosure
  slug: apache-lucene-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-lucene
tags:
- Full-Text Search
- Indexing
- Java
- Search
- Text Analysis
- Vector Search
use_cases:
- description: Power full-text search across enterprise documents, emails, databases, and file systems.
  name: Enterprise Search
- description: Implement fast, relevant product search with facets, autocomplete, and spell correction.
  name: E-Commerce Product Search
- description: Index and search structured and unstructured log data for observability and security analytics.
  name: Log and Event Search
- description: Combine keyword search with vector embeddings for hybrid semantic and lexical retrieval.
  name: Semantic Search
- description: Build searchable knowledge bases and documentation portals with rich query capabilities.
  name: Knowledge Base Search
website: https://www.apache.org/
---
