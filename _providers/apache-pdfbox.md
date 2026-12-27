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
    openapi_examples: verified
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
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Apache PDFBox Agentic Access
  operation_count: 8
  slug: apache-pdfbox-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 5
apis:
- baseURL_template: https://{host}/pdfbox
  baseurl_source: spec_template
  description: The Documents API from Apache PDFBox — 3 operation(s) for documents.
  name: Apache PDFBox Documents API
  slug: apache-pdfbox-documents-api
- baseURL_template: https://{host}/pdfbox
  baseurl_source: spec_template
  description: The Forms API from Apache PDFBox — 1 operation(s) for forms.
  name: Apache PDFBox Forms API
  slug: apache-pdfbox-forms-api
- baseURL_template: https://{host}/pdfbox
  baseurl_source: spec_template
  description: The Operations API from Apache PDFBox — 2 operation(s) for operations.
  name: Apache PDFBox Operations API
  slug: apache-pdfbox-operations-api
- baseURL_template: https://{host}/pdfbox
  baseurl_source: spec_template
  description: The Pages API from Apache PDFBox — 1 operation(s) for pages.
  name: Apache PDFBox Pages API
  slug: apache-pdfbox-pages-api
- baseURL_template: https://{host}/pdfbox
  baseurl_source: spec_template
  description: The Signatures API from Apache PDFBox — 1 operation(s) for signatures.
  name: Apache PDFBox Signatures API
  slug: apache-pdfbox-signatures-api
artifact_total: 68
collections:
- collection_type: open
  name: Apache PDFBox Documents API
  slug: open-apache-pdfbox-documents-api
- collection_type: open
  name: Apache PDFBox Documents Forms API
  slug: open-apache-pdfbox-forms-api
- collection_type: open
  name: Apache PDFBox Documents Operations API
  slug: open-apache-pdfbox-operations-api
- collection_type: open
  name: Apache PDFBox Documents Pages API
  slug: open-apache-pdfbox-pages-api
- collection_type: open
  name: Apache PDFBox Documents Signatures API
  slug: open-apache-pdfbox-signatures-api
common:
- group: commercial
  href: https://artifacts.apis.io/apache-pdfbox/plans/apache-pdfbox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-pdfbox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-pdfbox/rate-limits/apache-pdfbox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-pdfbox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-pdfbox/finops/apache-pdfbox-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-pdfbox-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: agent
  href: https://artifacts.apis.io/apache-pdfbox/agentic-access/apache-pdfbox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-pdfbox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-pdfbox/security/apache-pdfbox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-pdfbox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-pdfbox/security/apache-pdfbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-pdfbox-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/pdfbox
- group: docs
  title: ''
  type: Documentation
  url: https://pdfbox.apache.org/
- group: design
  href: https://artifacts.apis.io/apache-pdfbox/rules/apache-pdfbox-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-pdfbox-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-pdfbox/vocabulary/apache-pdfbox-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-pdfbox-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/apache-pdfbox/json-ld/apache-pdfbox-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-pdfbox-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://pdfbox.apache.org/blog/
created: '2026-03-16'
description: Apache PDFBox is an open-source Java library for working with PDF documents. It allows creation of new PDF documents, manipulation of existing documents, and the ability to extract content from documents with support for digital signatures.
examples:
- key_count: 3
  name: Apache PDFBox Create Document Request Example
  slug: apache-pdfbox-create-document-request-example
- key_count: 5
  name: Apache PDFBox Document Info Example
  slug: apache-pdfbox-document-info-example
- key_count: 7
  name: Apache PDFBox Document Metadata Example
  slug: apache-pdfbox-document-metadata-example
- key_count: 4
  name: Apache PDFBox Form Field Example
  slug: apache-pdfbox-form-field-example
- key_count: 2
  name: Apache PDFBox Form Fields Example
  slug: apache-pdfbox-form-fields-example
- key_count: 2
  name: Apache PDFBox Merge Request Example
  slug: apache-pdfbox-merge-request-example
- key_count: 4
  name: Apache PDFBox Page Info Example
  slug: apache-pdfbox-page-info-example
- key_count: 3
  name: Apache PDFBox Page List Example
  slug: apache-pdfbox-page-list-example
- key_count: 4
  name: Apache PDFBox Sign Request Example
  slug: apache-pdfbox-sign-request-example
- key_count: 1
  name: Apache PDFBox Split Request Example
  slug: apache-pdfbox-split-request-example
- key_count: 4
  name: Apache PDFBox Text Extraction Result Example
  slug: apache-pdfbox-text-extraction-result-example
features:
- description: Extract plain text and structured content from PDF documents
  name: PDF Text Extraction
- description: Create new PDF documents programmatically with Java API
  name: PDF Creation
- description: Merge, split, rotate, and resize pages in existing PDFs
  name: PDF Manipulation
- description: Apply and verify digital signatures for document authenticity
  name: Digital Signatures
- description: Read and fill interactive PDF forms (AcroForms)
  name: Form Filling
- description: Validate and create PDF/A documents for archiving
  name: PDF/A Validation
- description: Embed and extract fonts, handle Type 1, TrueType, and OpenType
  name: Font Handling
finops:
- has_sources: false
  method: generated
  name: Apache PDFBox Finops
  primary_unit: request
  service_category: API
  slug: apache-pdfbox-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-pdfbox.png
integrations:
- description: Content detection and text extraction integration
  name: Apache Tika
- description: Spring Boot starter for PDF processing in web applications
  name: Spring Boot
- description: Available as org.apache.pdfbox on Maven Central
  name: Maven Central
- description: Complementary PDF library for advanced PDF generation
  name: iText/OpenPDF
json_schemas:
- name: CreateDocumentRequest
  property_count: 3
  slug: apache-pdfbox-create-document-request
- name: DocumentInfo
  property_count: 5
  slug: apache-pdfbox-document-info
- name: DocumentMetadata
  property_count: 7
  slug: apache-pdfbox-document-metadata
- name: FormField
  property_count: 4
  slug: apache-pdfbox-form-field
- name: FormFields
  property_count: 2
  slug: apache-pdfbox-form-fields
- name: MergeRequest
  property_count: 2
  slug: apache-pdfbox-merge-request
- name: PageInfo
  property_count: 4
  slug: apache-pdfbox-page-info
- name: PageList
  property_count: 3
  slug: apache-pdfbox-page-list
- name: SignRequest
  property_count: 4
  slug: apache-pdfbox-sign-request
- name: SplitRequest
  property_count: 1
  slug: apache-pdfbox-split-request
- name: TextExtractionResult
  property_count: 4
  slug: apache-pdfbox-text-extraction-result
json_structures:
- name: Apache PDFBox Create Document Request Structure
  property_count: 3
  slug: apache-pdfbox-create-document-request-structure
- name: Apache PDFBox Document Info Structure
  property_count: 5
  slug: apache-pdfbox-document-info-structure
- name: Apache PDFBox Document Metadata Structure
  property_count: 7
  slug: apache-pdfbox-document-metadata-structure
- name: Apache PDFBox Form Field Structure
  property_count: 4
  slug: apache-pdfbox-form-field-structure
- name: Apache PDFBox Form Fields Structure
  property_count: 2
  slug: apache-pdfbox-form-fields-structure
- name: Apache PDFBox Merge Request Structure
  property_count: 2
  slug: apache-pdfbox-merge-request-structure
- name: Apache PDFBox Page Info Structure
  property_count: 4
  slug: apache-pdfbox-page-info-structure
- name: Apache PDFBox Page List Structure
  property_count: 3
  slug: apache-pdfbox-page-list-structure
- name: Apache PDFBox Sign Request Structure
  property_count: 4
  slug: apache-pdfbox-sign-request-structure
- name: Apache PDFBox Split Request Structure
  property_count: 1
  slug: apache-pdfbox-split-request-structure
- name: Apache PDFBox Text Extraction Result Structure
  property_count: 4
  slug: apache-pdfbox-text-extraction-result-structure
jsonld:
- class_count: 11
  name: Apache Pdfbox Context
  property_count: 32
  slug: apache-pdfbox-context
layout: provider
modified: '2026-05-19'
name: Apache PDFBox
nav: Providers
network: true
overview: 'Apache PDFBox is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Documents API, Forms API, Operations API, and 2 more. Tagged areas include Document Processing, Java, PDF, Text Extraction, and Apache.


  The Apache PDFBox catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache PDFBox''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Apache PDFBox Plans Pricing
  plan_count: 3
  slug: apache-pdfbox-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Apache PDFBox Rate Limits
  slug: apache-pdfbox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache PDFBox — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-pdfbox-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Apache PDFBox API Rules
  rule_count: 12
  severity_counts:
    error: 5
    hint: 0
    info: 3
    warn: 4
  slug: apache-pdfbox-spectral-rules
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 21.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.72
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 23.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 21.4
  previous_composite: 21.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 6
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-pdfbox/apache-pdfbox-2026-06-20T172133.png
security:
- kind: domain-security
  name: Apache PDFBox Domain Security
  slug: apache-pdfbox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache PDFBox Vulnerability Disclosure
  slug: apache-pdfbox-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-pdfbox
tags:
- Document Processing
- Java
- PDF
- Text Extraction
- Apache
- Open Source
use_cases:
- description: Extract data from PDF invoices for automated processing
  name: Invoice Processing
- description: Generate PDF reports, contracts, and certificates programmatically
  name: Document Generation
- description: Digitally sign and verify legal documents
  name: Legal Document Management
- description: Fill PDF forms and extract submitted data
  name: Form Data Collection
- description: Convert documents to PDF/A for long-term archiving
  name: Archive Management
website: https://www.apache.org/
---
