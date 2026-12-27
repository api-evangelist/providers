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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 16.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Apache Tika Agentic Access
  operation_count: 33
  slug: apache-tika-agentic-access
  summary_line: 33 operations · 23 acting
api_count: 13
apis:
- description: The Tika Java API provides the AutoDetectParser for automatic format detection and parsing, Metadata class for reading extracted metadata fields, ContentHandler for streaming SAX-based text extraction
  name: Apache Tika Java API
  slug: apache-tika-java-api
- baseURL: http://localhost:9998
  baseurl_source: spec
  description: The Apache Tika Server REST API API from Apache Tika — 1 operation(s) for apache tika server rest api.
  name: Apache Tika Apache Tika Server REST API
  phrasing_intents:
  - id: getRoot
    intent: Open the Tika server welcome page
    question: What does the Tika server welcome page say?
  phrasing_ops: 1
  slug: apache-tika-apache-tika-server-rest-api-api
- baseURL: http://localhost:9998
  baseurl_source: spec
  description: The Detect API from Apache Tika — 1 operation(s) for detect.
  name: Apache Tika Detect API
  phrasing_intents:
  - id: putDetectStream
    intent: Detect the MIME type of a stream
    question: How do I detect the MIME type of a file I upload as a stream?
  phrasing_ops: 1
  slug: apache-tika-detect-api
- baseURL: http://localhost:9998
  baseurl_source: spec
  description: The Detectors API from Apache Tika — 1 operation(s) for detectors.
  name: Apache Tika Detectors API
  phrasing_intents:
  - id: getDetectors
    intent: List the detectors Tika can use
    question: Which detectors are registered on my Tika server?
  phrasing_ops: 1
  slug: apache-tika-detectors-api
- baseURL: http://localhost:9998
  baseurl_source: spec
  description: The Language API from Apache Tika — 2 operation(s) for language.
  name: Apache Tika Language API
  phrasing_intents:
  - id: putLanguageStream
    intent: Detect the language of a stream
    question: How do I detect the language of a file I upload as a stream?
  - id: postLanguageStream
    intent: Detect the language of a stream (POST)
    question: Can I POST a document stream to detect its language?
  - id: putLanguageString
    intent: Detect the language of a text string
    question: How do I detect the language of a plain text string?
  - id: postLanguageString
    intent: Detect the language of a text string (POST)
    question: Can I POST a text string to detect its language?
  phrasing_ops: 4
  slug: apache-tika-language-api
- baseURL: http://localhost:9998
  baseurl_source: spec
  description: The Meta API from Apache Tika — 3 operation(s) for meta.
  name: Apache Tika Meta API
  phrasing_intents:
  - id: getMeta
    intent: Get the Tika server metadata identity
    question: What does the Tika server report about itself?
  - id: putMeta
    intent: Extract metadata from a document
    question: How do I extract metadata from a document with Tika?
  - id: getMetaByKey
    intent: Get a metadata key
    question: Can I fetch one metadata key by its name?
  - id: putMetaByKey
    intent: Extract a specific metadata key
    question: Can I extract just one metadata key from a document?
  - id: postMetaForm
    intent: Extract metadata from a multipart form upload
    question: How do I upload a file as a multipart form to extract metadata?
  phrasing_ops: 5
  slug: apache-tika-meta-api
- baseURL: http://localhost:9998
  baseurl_source: spec
  description: The Mime Types API from Apache Tika — 1 operation(s) for mime types.
  name: Apache Tika Mime Types API
  phrasing_intents:
  - id: getMimeTypes
    intent: List MIME types Tika supports
    question: Which MIME types does Apache Tika recognize?
  phrasing_ops: 1
  slug: apache-tika-mime-types-api
- baseURL: http://localhost:9998
  baseurl_source: spec
  description: The Parsers API from Apache Tika — 2 operation(s) for parsers.
  name: Apache Tika Parsers API
  phrasing_intents:
  - id: getParsers
    intent: List parsers registered on the server
    question: Which parsers are registered on the Tika server?
  - id: getParsersDetails
    intent: Get detailed parser information
    question: What does each registered parser support and how do I configure it?
  phrasing_ops: 2
  slug: apache-tika-parsers-api
- baseURL: http://localhost:9998
  baseurl_source: spec
  description: The Rmeta API from Apache Tika — 5 operation(s) for rmeta.
  name: Apache Tika Rmeta API
  phrasing_intents:
  - id: getRmeta
    intent: Get recursive metadata identity
    question: What does the recursive metadata endpoint return for a file?
  - id: putRmeta
    intent: Extract recursive metadata
    question: How do I extract metadata recursively from a file?
  - id: putRmetaText
    intent: Extract metadata with plain text
    question: Can I get plain text along with metadata from a file?
  - id: putRmetaHtml
    intent: Extract metadata with HTML
    question: Can I get HTML content along with metadata?
  - id: putRmetaIgnore
    intent: Extract metadata without content
    question: Is there a way to get metadata without returning the file content?
  - id: postRmetaForm
    intent: Upload a file and get recursive metadata
    question: How do I upload a file and get its recursive metadata in one request?
  phrasing_ops: 6
  slug: apache-tika-rmeta-api
- baseURL: http://localhost:9998
  baseurl_source: spec
  description: The Status API from Apache Tika — 1 operation(s) for status.
  name: Apache Tika Status API
  phrasing_intents:
  - id: getStatus
    intent: Check the Tika server status
    question: Is the Tika server up and running?
  phrasing_ops: 1
  slug: apache-tika-status-api
- baseURL: http://localhost:9998
  baseurl_source: spec
  description: The Tika API from Apache Tika — 4 operation(s) for tika.
  name: Apache Tika API
  phrasing_intents:
  - id: getTika
    intent: Check the Tika server status
    question: Is the Tika server up and responding?
  - id: putTika
    intent: Extract content and metadata from a document
    question: How do I extract text and metadata from a PDF or Word file?
  - id: putTikaMain
    intent: Extract only the main text of a document
    question: Can I get just the main body text of a document without metadata?
  - id: putTikaText
    intent: Extract plain text from a document
    question: How do I get plain text without any formatting or metadata?
  - id: postTikaForm
    intent: Upload a file via multipart form for extraction
    question: Can I upload a file as a multipart form to extract its content?
  phrasing_ops: 5
  slug: apache-tika-tika-api
- baseURL: http://localhost:9998
  baseurl_source: spec
  description: The Translate API from Apache Tika — 2 operation(s) for translate.
  name: Apache Tika Translate API
  phrasing_intents:
  - id: putTranslateAllByTranslatorBySrcByDest
    intent: Translate text with a named translator (PUT)
    question: Can I POST a text translation request to Tika with a specific translator?
  - id: postTranslateAllByTranslatorBySrcByDest
    intent: Translate text with a named translator (POST)
    question: How do I POST a translation to Tika using a specific translator?
  - id: putTranslateAllBySrcByDest
    intent: Translate text with the default translator (PUT)
    question: Can I PUT a translation request to Tika without naming a translator?
  - id: postTranslateAllBySrcByDest
    intent: Translate text with the default translator (POST)
    question: How do I POST a translation to Tika without naming a translator?
  phrasing_ops: 4
  slug: apache-tika-translate-api
- baseURL: http://localhost:9998
  baseurl_source: spec
  description: The Unpack API from Apache Tika — 2 operation(s) for unpack.
  name: Apache Tika Unpack API
  phrasing_intents:
  - id: putUnpack
    intent: Unpack embedded resources of an archive
    question: How do I extract the files inside an archive I upload?
  - id: putUnpackAll
    intent: Unpack every embedded resource recursively
    question: Can I unpack all embedded resources of an archive, including nested archives?
  phrasing_ops: 2
  slug: apache-tika-unpack-api
artifact_total: 49
collections:
- collection_type: open
  name: Apache Tika Server REST Apache Tika Server REST API API
  slug: open-apache-tika-apache-tika-server-rest-api-api
- collection_type: open
  name: Apache Tika Server REST Apache Tika Server REST API Detect API
  slug: open-apache-tika-detect-api
- collection_type: open
  name: Apache Tika Server REST Apache Tika Server REST API Detectors API
  slug: open-apache-tika-detectors-api
- collection_type: open
  name: Apache Tika Server REST Apache Tika Server REST API Language API
  slug: open-apache-tika-language-api
- collection_type: open
  name: Apache Tika Server REST Apache Tika Server REST API Meta API
  slug: open-apache-tika-meta-api
- collection_type: open
  name: Apache Tika Server REST Apache Tika Server REST API Mime Types API
  slug: open-apache-tika-mime-types-api
- collection_type: open
  name: Apache Tika Server REST Apache Tika Server REST API Parsers API
  slug: open-apache-tika-parsers-api
- collection_type: open
  name: Apache Tika Server REST Apache Tika Server REST API Rmeta API
  slug: open-apache-tika-rmeta-api
- collection_type: open
  name: Apache Tika Server REST Apache Tika Server REST API Status API
  slug: open-apache-tika-status-api
- collection_type: open
  name: Apache Server REST Apache Server REST API Tika API
  slug: open-apache-tika-tika-api
- collection_type: open
  name: Apache Tika Server REST Apache Tika Server REST API Translate API
  slug: open-apache-tika-translate-api
- collection_type: open
  name: Apache Tika Server REST Apache Tika Server REST API Unpack API
  slug: open-apache-tika-unpack-api
- collection_type: open
  name: Apache Tika Server REST API
  slug: open-apache-tika
common:
- group: other
  href: https://artifacts.apis.io/apache-tika/capabilities/apache-tika-capability-edges.yml
  title: Apache Tika Business Capability Map
  type: CapabilityMap
  url: capabilities/apache-tika-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/apache-tika/plans/apache-tika-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-tika-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-tika/rate-limits/apache-tika-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-tika-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-tika/finops/apache-tika-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-tika-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/tika/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/tika/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/tika/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-tika/agentic-access/apache-tika-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-tika-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-tika/security/apache-tika-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-tika-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-tika/security/apache-tika-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-tika-domain-security.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/tika
- group: docs
  title: ''
  type: Documentation
  url: https://tika.apache.org/
- group: start
  title: ''
  type: Portal
  url: https://tika.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://tika.apache.org/gettingstarted.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/apache/tika/releases
- group: operate
  title: ''
  type: Support
  url: https://cwiki.apache.org/confluence/display/TIKA/MailingLists
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: build
  title: Python Tika Package
  type: SDKs
  url: https://pypi.org/project/tika/
created: '2026-03-16'
description: Apache Tika is a toolkit for detecting and extracting metadata and structured text content from over 1,000 file formats including PDF, Microsoft Office (Word, Excel, PowerPoint), OpenDocument, HTML, XML, images, audio, video, and archive formats. Tika provides a REST API server, Java library, and command-line tool. It is used by Apache Solr, Apache Nutch, and many other systems for content extraction and indexing. It is maintained by the Apache Software Foundation.
features:
- description: Detect and extract content from over 1,000 file formats using parser plugins.
  name: 1000+ Format Support
- description: Extract document metadata including author, creation date, title, and format-specific properties.
  name: Metadata Extraction
- description: Automatic language detection from extracted text content.
  name: Language Detection
- description: Accurate MIME type detection based on file content (magic bytes) not just file extension.
  name: MIME Type Detection
- description: Standalone HTTP server for document processing without Java library dependency.
  name: REST Server
- description: Optional Tesseract OCR integration for text extraction from images and scanned PDFs.
  name: OCR Integration
- description: Recursive parsing of archive formats (ZIP, TAR, JAR) and embedded documents.
  name: Recursive Parsing
finops:
- has_sources: false
  method: generated
  name: Apache Tika Finops
  primary_unit: request
  service_category: API
  slug: apache-tika-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-tika.png
integrations:
- description: Solr Cell uses Tika for extracting text from uploaded documents for indexing.
  name: Apache Solr
- description: Nutch web crawler uses Tika for parsing fetched web page content.
  name: Apache Nutch
- description: Ingest attachment processor uses Tika for document content extraction.
  name: Elasticsearch
- description: Optional Tesseract integration for OCR on images and scanned documents.
  name: Tesseract OCR
- description: NiFi processor integration for automated document parsing workflows.
  name: Apache NiFi
layout: provider
modified: '2026-09-16'
name: Apache Tika
nav: Providers
network: true
overview: 'Apache Tika is listed with 13 APIs on the [APIs.io](https://apis.io/) network, including Apache Tika Server REST API, Detect API, Detectors API, and 10 more. Tagged areas include Content Extraction, Document Processing, Metadata, Text Extraction, and Open Source.


  The Apache Tika catalog on APIs.io includes 1 Spectral governance ruleset.


  Apache Tika''s developer surface includes documentation, developer portal, getting-started guide, release notes, support, and 15 more developer resources.'
plans:
- name: Apache Tika Plans Pricing
  plan_count: 3
  slug: apache-tika-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Apache Tika Rate Limits
  slug: apache-tika-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Apache Tika API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: apache-tika-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: base
      contribution: 4.39
      facet: open_source
      score: 75.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.43
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 42.0
    developer_ergonomics: 25.6
    discoverability: 62.5
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 75.0
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-tika/apache-tika-2026-06-20T172153.png
security:
- kind: domain-security
  name: Apache Tika Domain Security
  slug: apache-tika-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Tika Vulnerability Disclosure
  slug: apache-tika-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-tika
tags:
- Content Extraction
- Document Processing
- Metadata
- Text Extraction
- Open Source
use_cases:
- description: Extract text from documents for indexing in Apache Solr or Elasticsearch.
  name: Search Indexing
- description: Automated metadata extraction and classification for document management systems.
  name: Document Intelligence
- description: Batch content extraction during digital archive migration and transformation.
  name: Content Migration
- description: Legal e-discovery content extraction from diverse document collections.
  name: E-Discovery
website: https://www.apache.org/
---
