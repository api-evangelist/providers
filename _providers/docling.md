---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Docling Agentic Access
  operation_count: 9
  slug: docling-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 2
apis:
- description: Model Context Protocol server that exposes Docling document parsing as MCP tools so Claude, Cursor, Gemini, and other MCP-aware agents can convert PDFs, Office files, and images into structured `Docli
  name: Docling MCP Server
  slug: docling-mcp-server
- description: Canonical `DoclingDocument` data model and serialization primitives — text, tables, pictures, layout, hierarchy, bounding boxes, provenance — shared by the Docling library, Docling Serve, the Java por
  name: Docling Core Types
  slug: docling-core
- description: Native C++ PDF parsing engine used by Docling to extract text with precise coordinates from programmatic (non-scanned) PDF files. Distributed as a Python extension.
  name: Docling Parse PDF Extractor
  slug: docling-parse
- description: Open-weight IBM Research models that power Docling's understanding pipeline — DocLayout (layout detection and reading order), TableFormer (table structure), code- and formula-recognition heads, pictur
  name: Docling IBM Models
  slug: docling-ibm-models
- description: End-to-end evaluation framework for document parsing models and services. Provides standard datasets and metrics for layout, tables, OCR, and reading-order quality so teams can benchmark Docling — and
  name: Docling Eval
  slug: docling-eval
- description: Tools for synthesizing labeled document data from real corpora — useful for fine-tuning layout, table, and reading-order models, and for stress-testing downstream RAG pipelines.
  name: Docling Synthetic Data Generation
  slug: docling-sdg
- description: Transform unstructured documents — once normalized to `DoclingDocument` — into validated, rich, queryable knowledge graphs. Intended for GraphRAG and entity-extraction workflows on top of Docling outp
  name: Docling Graph
  slug: docling-graph
- description: Reference agent that reads, writes, and edits documents using Docling as the IO layer. Demonstrates how Docling output composes with tool-using LLMs to produce structured edits.
  name: Docling Agent
  slug: docling-agent
- description: Go-based Kubernetes operator that deploys and manages Docling Serve workloads — model cache PVCs, GPU/CPU pools, RQ workers, replica sets with sticky sessions, OAuth — from a single CR.
  name: Docling Kubernetes Operator
  slug: docling-operator
- description: A Java API for Docling that lets JVM applications call into the Docling pipeline. Complementary to `docling4j`, which targets Java-native document understanding integrations.
  name: Docling Java Bindings
  slug: docling-java
- description: Brings Docling document understanding into Java projects with idiomatic Java APIs over the Docling serialization format.
  name: Docling4j
  slug: docling4j
- description: TypeScript/JavaScript types and helpers for consuming Docling output (DoclingDocument JSON, DocTags) in Node.js and browser applications.
  name: Docling TypeScript
  slug: docling-ts
- description: First-party LangChain document loader and chunker for Docling. Drops Docling output directly into LangChain retrieval pipelines.
  name: Docling LangChain Integration
  slug: docling-langchain
- description: Shared job-runner primitives used by Docling Serve and the Docling Operator to dispatch conversion work across RQ workers and Ray.
  name: Docling Jobkit
  slug: docling-jobkit
- baseURL: http://localhost:5001
  baseurl_source: spec
  description: Asynchronous conversion submission.
  name: Docling Async API
  phrasing_intents:
  - id: convertSourceAsync
    intent: Submit a URL-based conversion job
    question: How do I convert a document from a URL asynchronously?
  - id: convertFileAsync
    intent: Convert an uploaded file asynchronously
    question: How do I convert an uploaded PDF or image file asynchronously?
  phrasing_ops: 2
  slug: docling-async-api
- baseURL: http://localhost:5001
  baseurl_source: spec
  description: Health and metadata.
  name: Docling System API
  phrasing_intents:
  - id: getHealth
    intent: Check Docling Serve health
    question: Is Docling Serve up and ready?
  - id: getOpenApiSpec
    intent: Get the running Docling Serve OpenAPI spec
    question: Where can I get the live OpenAPI spec for this Docling Serve instance?
  phrasing_ops: 2
  slug: docling-system-api
- baseURL: http://localhost:5001
  baseurl_source: spec
  description: Task status, results, and streaming.
  name: Docling Tasks API
  phrasing_intents:
  - id: pollTaskStatus
    intent: Check an asynchronous conversion task
    question: Has my document conversion task finished yet?
  - id: getTaskResult
    intent: Get a completed conversion task's result
    question: Where do I get the parsed document once my conversion task is done?
  phrasing_ops: 2
  slug: docling-tasks-api
- baseURL: file:///usr/local/bin
  baseurl_source: spec
  description: Document conversion operations.
  name: Docling Convert API
  phrasing_intents:
  - id: cliConvert
    intent: Convert a document to another format
    question: How do I convert a PDF to Markdown using the Docling CLI?
  - id: convertSource
    intent: Convert documents from URLs or base64
    question: How do I turn a PDF hosted on a website into a plain text document?
  - id: convertFile
    intent: Convert uploaded documents
    question: How do I convert documents I upload as form data?
  phrasing_ops: 3
  slug: docling-convert-api
artifact_total: 53
collections:
- collection_type: open
  name: Docling CLI as REST Async API
  slug: open-docling-async-api
- collection_type: open
  name: Docling CLI as REST
  slug: open-docling-cli
- collection_type: open
  name: Docling CLI as REST Async Convert API
  slug: open-docling-convert-api
- collection_type: open
  name: Docling Serve REST API
  slug: open-docling-serve
- collection_type: open
  name: Docling CLI as REST Async System API
  slug: open-docling-system-api
- collection_type: open
  name: Docling CLI as REST Async Tasks API
  slug: open-docling-tasks-api
common:
- group: design
  href: https://artifacts.apis.io/docling/rules/docling-rules.yml
  title: ''
  type: Spectral
  url: rules/docling-rules.yml
- group: design
  href: https://artifacts.apis.io/docling/rules/docling-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/docling-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/docling/vocabulary/docling-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/docling-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/docling/data-model/docling-data-model.yml
  title: ''
  type: DataModel
  url: data-model/docling-data-model.yml
- group: design
  href: https://artifacts.apis.io/docling/errors/docling-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/docling-problem-types.yml
- group: design
  href: https://artifacts.apis.io/docling/conformance/docling-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docling-conformance.yml
- group: other
  href: https://artifacts.apis.io/docling/overlays/docling-async-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/docling-async-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/docling/hosts/docling-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docling-hosts.yml
- group: build
  href: https://artifacts.apis.io/docling/integrations/docling-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/docling-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/docling/vendors/docling-vendors.yml
  title: ''
  type: Vendors
  url: vendors/docling-vendors.yml
- group: build
  href: https://artifacts.apis.io/docling/packages/docling-packages.yml
  title: ''
  type: Packages
  url: packages/docling-packages.yml
- group: other
  href: https://artifacts.apis.io/docling/capabilities/docling-capability-edges.yml
  title: Docling Business Capability Map
  type: CapabilityMap
  url: capabilities/docling-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://docling-project.github.io
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/docling-project/docling/blob/main/.github/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/docling/agentic-access/docling-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/docling-agentic-access.yml
- group: start
  title: ''
  type: Portal
  url: https://docling-project.github.io/docling/
- group: docs
  title: ''
  type: Documentation
  url: https://docling-project.github.io/docling/
- group: start
  title: ''
  type: GettingStarted
  url: https://docling-project.github.io/docling/getting_started/quickstart/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/docling-project/docling
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/docling-project
- group: commercial
  title: ''
  type: License
  url: https://github.com/docling-project/docling/blob/main/LICENSE
- group: build
  title: docling on PyPI
  type: SDKs
  url: https://pypi.org/project/docling/
- group: build
  title: docling-core on PyPI
  type: SDKs
  url: https://pypi.org/project/docling-core/
- group: build
  title: docling-serve on PyPI
  type: SDKs
  url: https://pypi.org/project/docling-serve/
- group: build
  title: Java bindings
  type: SDKs
  url: https://github.com/docling-project/docling-java
- group: build
  title: Docling4j
  type: SDKs
  url: https://github.com/docling-project/docling4j
- group: build
  title: TypeScript / JavaScript
  type: SDKs
  url: https://github.com/docling-project/docling-ts
- group: build
  title: ''
  type: CLI
  url: https://docling-project.github.io/docling/reference/cli/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/docling-project/docling/releases
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/docling-project/docling/blob/main/CHANGELOG.md
- group: operate
  title: ''
  type: Issues
  url: https://github.com/docling-project/docling/issues
- group: operate
  title: ''
  type: Forums
  url: https://github.com/docling-project/docling/discussions
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/docling-project/docling/blob/main/CONTRIBUTING.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/docling-project/docling/blob/main/CODE_OF_CONDUCT.md
- group: other
  title: LF AI and Data Foundation project page
  type: Governance
  url: https://lfaidata.foundation/projects/docling/
- group: other
  title: LF AI and Data Foundation
  type: Foundation
  url: https://lfaidata.foundation/
- group: other
  title: IBM DS4SD on Hugging Face
  type: Models
  url: https://huggingface.co/ds4sd
- group: other
  title: GraniteDocling-258M
  type: Models
  url: https://huggingface.co/ibm-granite/granite-docling-258M
- group: company
  title: IBM Research blog — Docling
  type: Blog
  url: https://research.ibm.com/blog/docling-generative-AI
- group: other
  title: Docling Technical Report
  type: AcademicPaper
  url: https://arxiv.org/abs/2408.09869
- group: build
  title: LangChain
  type: Integrations
  url: https://docling-project.github.io/docling/integrations/langchain/
- group: build
  title: LlamaIndex
  type: Integrations
  url: https://docling-project.github.io/docling/integrations/llamaindex/
- group: build
  title: Haystack
  type: Integrations
  url: https://docling-project.github.io/docling/integrations/haystack/
- group: build
  title: Crew AI
  type: Integrations
  url: https://docling-project.github.io/docling/integrations/crewai/
- group: build
  title: txtai
  type: Integrations
  url: https://docling-project.github.io/docling/integrations/txtai/
- group: build
  title: spaCy
  type: Integrations
  url: https://docling-project.github.io/docling/integrations/spacy/
- group: build
  title: Apify
  type: Integrations
  url: https://docling-project.github.io/docling/integrations/apify/
- group: build
  title: NVIDIA NIM / NeMo Retriever
  type: Integrations
  url: https://docling-project.github.io/docling/integrations/nvidia/
- group: build
  title: InstructLab
  type: Integrations
  url: https://docling-project.github.io/docling/integrations/instructlab/
- group: build
  title: Bee Agent Framework
  type: Integrations
  url: https://docling-project.github.io/docling/integrations/bee/
- group: other
  title: docling-serve container (Quay)
  type: ContainerImage
  url: https://quay.io/repository/docling-project/docling-serve
- group: other
  title: docling-serve container (GHCR)
  type: ContainerImage
  url: https://github.com/docling-project/docling-serve/pkgs/container/docling-serve
- group: other
  title: ''
  type: KubernetesOperator
  url: https://github.com/docling-project/docling-operator
coverage:
  checked: '2026-12-08'
  detail: Developer IBM Docling page returns HTML without any OpenAPI or other spec files.
  evidence:
  - status: 200
    url: https://developer.ibm.com/components/docling/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25T00:00:00.000Z'
description: Docling is an open-source toolkit for parsing diverse document formats — PDF, DOCX, PPTX, XLSX, HTML, images, audio, LaTeX, plain text — into a unified, lossless DoclingDocument representation that downstream generative AI and RAG systems can consume directly. It pairs IBM Research's DocLayout and TableFormer models with the GraniteDocling visual language model and pluggable OCR engines, runs entirely locally for air-gapped use, and ships as a Python library and CLI, a FastAPI HTTP service (docling-serve), an MCP server (docling-mcp), and a Kubernetes operator. Originally created by IBM Research Zurich; now hosted by the LF AI and Data Foundation under the MIT license.
examples:
- key_count: 3
  name: Docling Cli Convert Example
  slug: docling-cli-convert-example
- key_count: 3
  name: Docling Serve Convert Source Async Example
  slug: docling-serve-convert-source-async-example
- key_count: 2
  name: Docling Serve Convert Source Example
  slug: docling-serve-convert-source-example
features:
- Parses PDF, DOCX, PPTX, XLSX, HTML, PNG/TIFF/JPEG, WAV/MP3, WebVTT, LaTeX, and plain text
- Unified DoclingDocument representation with lossless JSON, Markdown, HTML, DocTags, and WebVTT exports
- Advanced PDF understanding — page layout, reading order, table structure, code, formulas, image classification
- TableFormer model for accurate table structure recognition
- GraniteDocling-258M visual language model pipeline for image-first document understanding
- OCR engines — EasyOCR, Tesseract, RapidOCR, Mac OCR — with per-language configuration
- Automatic Speech Recognition (ASR) for audio inputs (WAV, MP3) producing WebVTT
- Local, air-gapped execution — no data leaves the host
- MCP server (docling-mcp) exposes parsing as agent tools for Claude, Cursor, Gemini and other clients
- Docling Serve HTTP API with sync and async endpoints, WebSocket task streaming, and zip-bundle output
- Kubernetes-native deployment via the Docling Operator (model-cache PVCs, RQ workers, GPU pools, OAuth, sticky sessions)
- Plug-and-play integrations with LangChain, LlamaIndex, Haystack, Crew AI, txtai, Bee, spaCy
- Application-specific XML schemas (USPTO, JATS, XBRL)
- Knowledge-graph extraction via docling-graph
- Synthetic data generation via docling-sdg for fine-tuning
- End-to-end evaluation framework (docling-eval) with standard datasets and metrics
- Java, Java-native, TypeScript, and Swift (docling-snap) bindings
- Open-source MIT license, governed by the LF AI and Data Foundation
- Originated at IBM Research Zurich (AI for Knowledge team)
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/docling.png
json_schemas:
- name: DoclingConvertRequest
  property_count: 4
  slug: docling-convert-request
- name: DoclingDocument
  property_count: 12
  slug: docling-document
json_structures:
- name: Docling Document Structure
  property_count: 0
  slug: docling-document-structure
jsonld:
- class_count: 0
  name: Docling Context
  property_count: 12
  slug: docling-context
layout: provider
modified: '2026-09-16'
name: Docling
nav: Providers
network: true
overview: 'Docling publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Async API, System API, Tasks API, and 15 more. Tagged areas include Documents, Parsing, PDF, OCR, and Layout.


  The Docling catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Docling''s developer surface includes developer portal, documentation, getting-started guide, CLI, release notes, changelog, engineering blog, and 46 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Docling — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: docling-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Docling API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: docling-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    - against: base
      contribution: 2.36
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.85
  coverage:
    artifact_dirs: 27
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 31.8
    contract_quality: 62.3
    developer_ergonomics: 62.8
    discoverability: 57.1
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 65.0
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/docling/docling-2026-06-20T180109.png
slug: docling
tags:
- Documents
- Parsing
- PDF
- OCR
- Layout
- Tables
- RAG
- LLM
- Open Source
- IBM Research
- LF AI and Data
- MCP
- Knowledge Graph
- Generative AI
website: https://docling-project.github.io
---
