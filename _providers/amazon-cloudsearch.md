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
  - rate-limits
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
    auth_clarity: bearer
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
    openapi_examples: false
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
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Amazon CloudSearch Agentic Access
  operation_count: 26
  slug: amazon-cloudsearch-agentic-access
  summary_line: 26 operations · 25 acting
api_count: 3
apis:
- baseURL: https://cloudsearch.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing search domains
  name: Amazon CloudSearch Domains API
  phrasing_intents:
  - id: CreateDomain
    intent: Create a search domain
    question: How do I create a new search domain in CloudSearch?
  - id: DeleteDomain
    intent: Delete a search domain
    question: How do I permanently delete a search domain and all its data?
  - id: DescribeDomains
    intent: List or describe search domains
    question: Which search domains do I own?
  - id: IndexDocuments
    intent: Reindex a domain's documents
    question: How do I make CloudSearch start indexing documents again with the latest options?
  phrasing_ops: 4
  slug: amazon-cloudsearch-domains-api
- baseURL: https://cloudsearch.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for defining and managing index fields
  name: Amazon CloudSearch Index Fields API
  phrasing_intents:
  - id: DeleteIndexField
    intent: Remove an index field from a domain
    question: How do I remove a field from my CloudSearch domain's indexing?
  - id: DescribeIndexFields
    intent: Describe index fields in a domain
    question: What index fields are configured on my search domain?
  - id: DefineIndexField
    intent: Create or modify an index field
    question: How do I add a new field to my search domain?
  phrasing_ops: 3
  slug: amazon-cloudsearch-index-fields-api
- baseURL: https://cloudsearch.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudsearch Operations API from Amazon CloudSearch — 21 operation(s) for cloudsearch operations.
  name: Amazon CloudSearch Cloudsearch Operations API
  phrasing_intents:
  - id: BuildSuggesters
    intent: Rebuild a domain's suggesters
    question: How do I rebuild the suggesters on my CloudSearch domain?
  - id: DefineAnalysisScheme
    intent: Define an analysis scheme
    question: How do I configure language-specific text processing for a field?
  - id: DefineExpression
    intent: Define a search expression
    question: How do I create a custom expression for my search domain?
  - id: DefineIndexField
    intent: Define an index field
    question: How do I add a new field to my search domain?
  - id: DefineSuggester
    intent: Configure a suggester
    question: How do I get search suggestions as users type?
  - id: IndexDocuments
    intent: Re-index a domain's documents
    question: How do I make CloudSearch re-index my documents with the latest options?
  - id: DeleteAnalysisScheme
    intent: Delete an analysis scheme
    question: How do I remove an analysis scheme I no longer use?
  - id: DescribeAnalysisSchemes
    intent: Describe a domain's analysis schemes
    question: What analysis schemes are configured for my domain?
  phrasing_ops: 24
  slug: amazon-cloudsearch-operations-api
artifact_total: 69
collections:
- collection_type: open
  name: Amazon CloudSearch Domains API
  slug: open-amazon-cloudsearch-domains-api
- collection_type: open
  name: Amazon CloudSearch Domains Index Fields API
  slug: open-amazon-cloudsearch-index-fields-api
common:
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudsearch/finops/amazon-cloudsearch-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-cloudsearch-finops.yml
- group: operate
  href: https://artifacts.apis.io/amazon-cloudsearch/rate-limits/amazon-cloudsearch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-cloudsearch-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudsearch/rules/amazon-cloudsearch-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloudsearch-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudsearch/rules/amazon-cloudsearch-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloudsearch-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudsearch/rules/amazon-cloudsearch-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloudsearch-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudsearch/vocabulary/amazon-cloudsearch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cloudsearch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudsearch/data-model/amazon-cloudsearch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-cloudsearch-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amazon-cloudsearch/changelog/amazon-cloudsearch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-cloudsearch-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudsearch/conventions/amazon-cloudsearch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-cloudsearch-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/cloudsearch/latest/developerguide/document-history.html
- group: other
  href: https://artifacts.apis.io/amazon-cloudsearch/hosts/amazon-cloudsearch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-cloudsearch-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudsearch/vendors/amazon-cloudsearch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-cloudsearch-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-cloudsearch/packages/amazon-cloudsearch-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-cloudsearch-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: start
  title: ''
  type: Sandbox
  url: https://aws.amazon.com/console/
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: operate
  title: ''
  type: ChangeLog
  url: https://aws.amazon.com/cloudsearch/whats-new/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: auth
  href: https://artifacts.apis.io/amazon-cloudsearch/authentication/amazon-cloudsearch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-cloudsearch-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudsearch/plans/amazon-cloudsearch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-cloudsearch-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/amazon-cloudsearch/mcp/amazon-cloudsearch-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-cloudsearch-mcp.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudsearch/overlays/amazon-cloudsearch-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-cloudsearch-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-cloudsearch/agentic-access/amazon-cloudsearch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-cloudsearch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudsearch/security/amazon-cloudsearch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-cloudsearch-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudsearch/security/amazon-cloudsearch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-cloudsearch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudsearch/security/amazon-cloudsearch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-cloudsearch-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/cloudsearch/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/cloudsearch/latest/developerguide/what-is-cloudsearch.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/compute/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-cloudsearch
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: build
  href: https://artifacts.apis.io/amazon-cloudsearch/packages/amazon-cloudsearch-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-cloudsearch-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-cloudsearch/well-known/amazon-cloudsearch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-cloudsearch-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudsearch/well-known/amazon-cloudsearch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-cloudsearch-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-cloudsearch/llms/amazon-cloudsearch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-cloudsearch-llms.txt
- group: design
  href: https://artifacts.apis.io/amazon-cloudsearch/conformance/amazon-cloudsearch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-cloudsearch-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudsearch/lifecycle/amazon-cloudsearch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-cloudsearch-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudsearch/rules/amazon-cloudsearch-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-cloudsearch-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudsearch/vocabulary/amazon-cloudsearch-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cloudsearch-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudsearch/terms/amazon-cloudsearch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-cloudsearch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudsearch/compliance/amazon-cloudsearch-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-cloudsearch-compliance.yml
- group: docs
  href: https://artifacts.apis.io/amazon-cloudsearch/ai-preferences/amazon-cloudsearch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-cloudsearch-ai-preferences.yml
created: '2024-01-15'
description: Amazon CloudSearch is a managed search service that makes it easy to set up, manage, and scale a search solution for your website or application. Supports full-text search, Boolean search, faceted search, autocomplete, geospatial search, and 34 languages.
examples:
- key_count: 1
  name: Cloudsearch Create Domain Request Example
  slug: cloudsearch-create-domain-request-example
- key_count: 1
  name: Cloudsearch Create Domain Response Example
  slug: cloudsearch-create-domain-response-example
- key_count: 1
  name: Cloudsearch Define Index Field Request Example
  slug: cloudsearch-define-index-field-request-example
- key_count: 1
  name: Cloudsearch Define Index Field Response Example
  slug: cloudsearch-define-index-field-response-example
- key_count: 1
  name: Cloudsearch Delete Domain Response Example
  slug: cloudsearch-delete-domain-response-example
- key_count: 1
  name: Cloudsearch Describe Domains Response Example
  slug: cloudsearch-describe-domains-response-example
- key_count: 1
  name: Cloudsearch Describe Index Fields Response Example
  slug: cloudsearch-describe-index-fields-response-example
- key_count: 11
  name: Cloudsearch Domain Status Example
  slug: cloudsearch-domain-status-example
- key_count: 1
  name: Cloudsearch Index Documents Response Example
  slug: cloudsearch-index-documents-response-example
features:
- description: Set up, manage, and scale search without becoming a search expert.
  name: Managed Search Infrastructure
- description: Full-text search across 34 languages with language-specific analyzers.
  name: Multi-Language Support
- description: Narrow search results by category with faceted navigation.
  name: Faceted Search
- description: Real-time search suggestions as users type.
  name: Autocomplete Suggestions
- description: Automatically scale resources as data volume and query traffic change.
  name: Automatic Scaling
- description: Distribute search traffic across multiple availability zones with Multi-AZ.
  name: High Availability
finops:
- has_sources: true
  method: derived
  name: Amazon CloudSearch Finops
  primary_unit: 1,000 batch upload requests
  service_category: ''
  slug: amazon-cloudsearch-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Index documents stored in S3 buckets.
  name: Amazon S3
- description: Search DynamoDB data by exporting to CloudSearch.
  name: Amazon DynamoDB
- description: Control access to search domains with IAM policies.
  name: AWS IAM
- description: Cache search results at CloudFront edge for lower latency.
  name: Amazon CloudFront
json_schemas:
- name: DeleteIndexFieldRequest
  property_count: 2
  slug: amazon-cloudsearch-delete-index-field-request
- name: DeleteIndexFieldResponse
  property_count: 1
  slug: amazon-cloudsearch-delete-index-field-response
- name: DescribeAnalysisSchemesRequest
  property_count: 3
  slug: amazon-cloudsearch-describe-analysis-schemes-request
- name: DescribeAvailabilityOptionsRequest
  property_count: 2
  slug: amazon-cloudsearch-describe-availability-options-request
- name: DescribeDomainEndpointOptionsRequest
  property_count: 2
  slug: amazon-cloudsearch-describe-domain-endpoint-options-request
- name: DescribeExpressionsRequest
  property_count: 3
  slug: amazon-cloudsearch-describe-expressions-request
- name: DescribeIndexFieldsRequest
  property_count: 3
  slug: amazon-cloudsearch-describe-index-fields-request
- name: DescribeIndexFieldsResponse
  property_count: 1
  slug: amazon-cloudsearch-describe-index-fields-response
- name: DescribeSuggestersRequest
  property_count: 3
  slug: amazon-cloudsearch-describe-suggesters-request
- name: Amazon CloudSearch Domain
  property_count: 11
  slug: amazon-cloudsearch-domain
- name: UpdateAvailabilityOptionsRequest
  property_count: 2
  slug: amazon-cloudsearch-update-availability-options-request
- name: CreateDomainRequest
  property_count: 1
  slug: cloudsearch-create-domain-request
- name: CreateDomainResponse
  property_count: 1
  slug: cloudsearch-create-domain-response
- name: DefineIndexFieldRequest
  property_count: 1
  slug: cloudsearch-define-index-field-request
- name: DefineIndexFieldResponse
  property_count: 1
  slug: cloudsearch-define-index-field-response
- name: DeleteDomainResponse
  property_count: 1
  slug: cloudsearch-delete-domain-response
- name: DescribeDomainsResponse
  property_count: 1
  slug: cloudsearch-describe-domains-response
- name: DescribeIndexFieldsResponse
  property_count: 1
  slug: cloudsearch-describe-index-fields-response
- name: DomainStatus
  property_count: 11
  slug: cloudsearch-domain-status
- name: IndexDocumentsResponse
  property_count: 1
  slug: cloudsearch-index-documents-response
json_structures:
- name: Cloudsearch Create Domain Request Structure
  property_count: 1
  slug: cloudsearch-create-domain-request-structure
- name: Cloudsearch Create Domain Response Structure
  property_count: 1
  slug: cloudsearch-create-domain-response-structure
- name: Cloudsearch Define Index Field Request Structure
  property_count: 1
  slug: cloudsearch-define-index-field-request-structure
- name: Cloudsearch Define Index Field Response Structure
  property_count: 1
  slug: cloudsearch-define-index-field-response-structure
- name: Cloudsearch Delete Domain Response Structure
  property_count: 1
  slug: cloudsearch-delete-domain-response-structure
- name: Cloudsearch Describe Domains Response Structure
  property_count: 1
  slug: cloudsearch-describe-domains-response-structure
- name: Cloudsearch Describe Index Fields Response Structure
  property_count: 1
  slug: cloudsearch-describe-index-fields-response-structure
- name: Cloudsearch Domain Status Structure
  property_count: 11
  slug: cloudsearch-domain-status-structure
- name: Cloudsearch Index Documents Response Structure
  property_count: 1
  slug: cloudsearch-index-documents-response-structure
jsonld:
- class_count: 9
  name: Amazon Cloudsearch Context
  property_count: 16
  slug: amazon-cloudsearch-context
layout: provider
modified: '2026-06-20'
name: Amazon CloudSearch
nav: Providers
network: true
overview: 'Amazon CloudSearch is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Domains API, Index Fields API, and Cloudsearch Operations API. Tagged areas include Amazon Web Services, Cloud Search, Search, Full-Text Search, and Managed.


  The Amazon CloudSearch catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon CloudSearch''s developer surface includes changelog, sandbox, getting-started guide, authentication, developer portal, documentation, support, and 44 more developer resources.'
plans:
- name: Amazon CloudSearch Plans Pricing
  plan_count: 2
  slug: amazon-cloudsearch-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Amazon CloudSearch Rate Limits
  slug: amazon-cloudsearch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon CloudSearch — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-cloudsearch-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Amazon CloudSearch API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 3
  slug: amazon-cloudsearch-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Amazon CloudSearch API Rules
  rule_count: 24
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 10
  slug: amazon-cloudsearch-spectral-rules
score:
  band: exemplar
  composite: 82.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 74.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 82.24
  coverage:
    artifact_dirs: 42
    catalog_earned: 92.0
    catalog_earned_first_party: 20.0
    catalog_gap: 23.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 81.5
    developer_ergonomics: 79.1
    discoverability: 80.4
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 82.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/amazon-cloudsearch/amazon-cloudsearch-2026-07-25T195949.png
security:
- kind: authentication
  name: Amazon CloudSearch Authentication
  slug: amazon-cloudsearch-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon CloudSearch Domain Security
  slug: amazon-cloudsearch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon CloudSearch Vulnerability Disclosure
  slug: amazon-cloudsearch-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon CloudSearch Trust Center
  slug: amazon-cloudsearch-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-cloudsearch
tags:
- Amazon Web Services
- Cloud Search
- Search
- Full-Text Search
- Managed
use_cases:
- description: Add powerful full-text search capabilities to websites and web applications.
  name: Website Search
- description: Enable customers to find products with faceted filtering and relevance ranking.
  name: E-Commerce Product Search
- description: Search across large document repositories with Boolean and proximity search.
  name: Document Search
- description: Find resources by location with geospatial search queries.
  name: Geospatial Search
website: https://aws.amazon.com/cloudsearch/
---
