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
    agent_skills: documented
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
  score: 26.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Amazon Kinesis Data Firehose Agentic Access
  operation_count: 12
  slug: amazon-kinesis-firehose-agentic-access
  summary_line: 12 operations · 10 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://firehose.amazonaws.com
  baseurl_source: declared
  description: Firehose delivery stream management
  name: Amazon Kinesis Data Firehose Delivery Streams API
  phrasing_intents:
  - id: CreateDeliveryStream
    intent: Create a Firehose delivery stream
    question: How do I create a Kinesis Firehose stream to load data into S3?
  - id: DeleteDeliveryStream
    intent: Delete a Firehose delivery stream
    question: How do I delete a Firehose stream I no longer need?
  - id: DescribeDeliveryStream
    intent: Describe a Firehose delivery stream
    question: Is my Firehose stream active yet?
  - id: ListDeliveryStreams
    intent: List Firehose delivery streams
    question: Which Firehose streams do I have?
  - id: TagDeliveryStream
    intent: Tag a Firehose delivery stream
    question: How do I tag a Firehose stream for cost allocation?
  - id: UntagDeliveryStream
    intent: Untag a Firehose delivery stream
    question: How do I remove tags from a Firehose stream?
  - id: PutRecord
    intent: Write one record to a Firehose stream
    question: How do I send a single record into a Firehose stream?
  - id: PutRecordBatch
    intent: Write many records to a Firehose stream
    question: How do I send a batch of records into a Firehose stream at once?
  phrasing_ops: 9
  slug: amazon-kinesis-firehose-delivery-streams-api
- baseURL: https://firehose.amazonaws.com
  baseurl_source: declared
  description: The Kinesis Firehose Operations API from Amazon Kinesis Data Firehose — 3 operation(s) for kinesis firehose operations.
  name: Amazon Kinesis Data Firehose Kinesis Firehose Operations API
  phrasing_intents:
  - id: ListTagsForDeliveryStream
    intent: List tags on a delivery stream
    question: Which tags are attached to my Firehose delivery stream?
  - id: StartDeliveryStreamEncryption
    intent: Enable server-side encryption on a stream
    question: How do I turn on server-side encryption for a delivery stream?
  - id: StopDeliveryStreamEncryption
    intent: Disable server-side encryption on a stream
    question: Can I stop server-side encryption on a delivery stream?
  phrasing_ops: 3
  slug: amazon-kinesis-firehose-operations-api
artifact_total: 43
collections:
- collection_type: postman
  name: Amazon Kinesis Data Firehose Delivery Streams API
  slug: postman-amazon-kinesis-firehose-delivery-streams-api
- collection_type: open
  name: Amazon Kinesis Data Firehose Delivery Streams API
  slug: open-amazon-kinesis-firehose-delivery-streams-api
- collection_type: open
  name: Amazon Kinesis Data Firehose API
  slug: open-amazon-kinesis-firehose
common:
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-firehose/rules/amazon-kinesis-firehose-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-kinesis-firehose-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-firehose/rules/amazon-kinesis-firehose-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-kinesis-firehose-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-firehose/rules/amazon-kinesis-firehose-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-kinesis-firehose-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-firehose/vocabulary/amazon-kinesis-firehose-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-kinesis-firehose-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-kinesis-firehose/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-firehose/data-model/amazon-kinesis-firehose-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-kinesis-firehose-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-kinesis-firehose/cli/amazon-kinesis-firehose-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-kinesis-firehose-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-firehose/conventions/amazon-kinesis-firehose-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-kinesis-firehose-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-firehose/lifecycle/amazon-kinesis-firehose-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-kinesis-firehose-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-firehose/errors/amazon-kinesis-firehose-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-kinesis-firehose-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-firehose/conformance/amazon-kinesis-firehose-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-kinesis-firehose-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-kinesis-firehose/llms/amazon-kinesis-firehose-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-kinesis-firehose-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-kinesis-firehose/well-known/amazon-kinesis-firehose-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-kinesis-firehose-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-kinesis-firehose/well-known/amazon-kinesis-firehose-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-kinesis-firehose-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-kinesis-firehose/hosts/amazon-kinesis-firehose-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-kinesis-firehose-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-kinesis-firehose/integrations/amazon-kinesis-firehose-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-kinesis-firehose-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-kinesis-firehose/vendors/amazon-kinesis-firehose-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-kinesis-firehose-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-kinesis-firehose/packages/amazon-kinesis-firehose-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-kinesis-firehose-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-kinesis-firehose/packages/amazon-kinesis-firehose-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-kinesis-firehose-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/firehose/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-kinesis-firehose/plans/amazon-kinesis-firehose-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-kinesis-firehose-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-kinesis-firehose/rate-limits/amazon-kinesis-firehose-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-kinesis-firehose-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-kinesis-firehose/finops/amazon-kinesis-firehose-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-kinesis-firehose-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/firehose/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-kinesis-data-firehose/overview
- group: agent
  href: https://artifacts.apis.io/amazon-kinesis-firehose/agentic-access/amazon-kinesis-firehose-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-kinesis-firehose-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-kinesis-firehose/security/amazon-kinesis-firehose-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-kinesis-firehose-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-kinesis-firehose/security/amazon-kinesis-firehose-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-kinesis-firehose-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-kinesis-firehose/security/amazon-kinesis-firehose-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-kinesis-firehose-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-kinesis-firehose/authentication/amazon-kinesis-firehose-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-kinesis-firehose-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/kinesis/data-firehose/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/firehose/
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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/firehose/
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-firehose/rules/amazon-kinesis-firehose-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-kinesis-firehose-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-kinesis-firehose/vocabulary/amazon-kinesis-firehose-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-kinesis-firehose-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-kinesis-firehose/terms/amazon-kinesis-firehose-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-kinesis-firehose-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-kinesis-firehose/privacy/amazon-kinesis-firehose-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-kinesis-firehose-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-kinesis-firehose/compliance/amazon-kinesis-firehose-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-kinesis-firehose-compliance.yml
created: '2024-01-15'
description: Amazon Kinesis Data Firehose is the easiest way to reliably load streaming data into data lakes, data stores, and analytics services. It can capture, transform, and deliver streaming data to Amazon S3, Amazon Redshift, Amazon OpenSearch Service, Splunk, and any custom HTTP endpoint. It is a fully managed service that automatically scales to match the throughput of your data and requires no ongoing administration.
examples:
- key_count: 6
  name: Amazon Kinesis Data Firehose Delivery Stream Example
  slug: amazon-kinesis-firehose-delivery-stream-example
features:
- description: Fully managed service that automatically scales to match data throughput with no ongoing administration.
  name: Zero Administration
- description: Transform streaming data using AWS Lambda before delivering to destinations.
  name: Data Transformation
- description: Deliver data to Amazon S3, Redshift, OpenSearch Service, Splunk, Datadog, and custom HTTP endpoints.
  name: Multiple Destinations
- description: Automatically convert data formats such as JSON to Apache Parquet or Apache ORC before storing in S3.
  name: Format Conversion
- description: Compress data using GZIP, ZIP, or Snappy before delivering to S3 to reduce storage costs.
  name: Data Compression
finops:
- has_sources: true
  method: derived
  name: Amazon Kinesis Data Firehose Finops
  primary_unit: gb ingested
  service_category: ''
  slug: amazon-kinesis-firehose-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Deliver streaming data to S3 buckets as the primary data lake destination.
  name: Amazon S3
- description: Load streaming data into Redshift data warehouse for SQL analytics.
  name: Amazon Redshift
- description: Index streaming data in OpenSearch for real-time search and visualization.
  name: Amazon OpenSearch Service
- description: Transform and enrich streaming data using Lambda functions before delivery.
  name: AWS Lambda
- description: Send streaming data to Splunk for security and operational analytics.
  name: Splunk
json_schemas:
- name: DeliveryStream
  property_count: 6
  slug: amazon-kinesis-firehose-delivery-stream
- name: ListTagsForDeliveryStreamInput
  property_count: 3
  slug: amazon-kinesis-firehose-list-tags-for-delivery-stream-input
- name: ListTagsForDeliveryStreamOutput
  property_count: 2
  slug: amazon-kinesis-firehose-list-tags-for-delivery-stream-output
- name: StartDeliveryStreamEncryptionInput
  property_count: 2
  slug: amazon-kinesis-firehose-start-delivery-stream-encryption-input
- name: StartDeliveryStreamEncryptionOutput
  property_count: 0
  slug: amazon-kinesis-firehose-start-delivery-stream-encryption-output
- name: StopDeliveryStreamEncryptionInput
  property_count: 1
  slug: amazon-kinesis-firehose-stop-delivery-stream-encryption-input
- name: StopDeliveryStreamEncryptionOutput
  property_count: 0
  slug: amazon-kinesis-firehose-stop-delivery-stream-encryption-output
json_structures:
- name: Amazon Kinesis Data Firehose Delivery Stream Structure
  property_count: 6
  slug: amazon-kinesis-firehose-delivery-stream-structure
jsonld:
- class_count: 1
  name: Amazon Kinesis Firehose Context
  property_count: 7
  slug: amazon-kinesis-firehose-context
layout: provider
modified: '2026-09-16'
name: Amazon Kinesis Data Firehose
nav: Providers
network: true
overview: 'Amazon Kinesis Data Firehose is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Delivery Streams API and Kinesis Firehose Operations API. Tagged areas include Analytics, Amazon Web Services, Data Delivery, and Streaming.


  The Amazon Kinesis Data Firehose catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Kinesis Data Firehose''s developer surface includes CLI, pricing, getting-started guide, authentication, developer portal, documentation, support, and 44 more developer resources.'
plans:
- name: Amazon Kinesis Data Firehose Plans Pricing
  plan_count: 13
  slug: amazon-kinesis-firehose-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 6
  name: Amazon Kinesis Data Firehose Rate Limits
  slug: amazon-kinesis-firehose-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Amazon Kinesis Data Firehose — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: amazon-kinesis-firehose-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon Kinesis Data Firehose API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: amazon-kinesis-firehose-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Amazon Kinesis Data Firehose API Rules
  rule_count: 23
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 14
  slug: amazon-kinesis-firehose-spectral-rules
score:
  band: exemplar
  composite: 75.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 71.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.07
  coverage:
    artifact_dirs: 45
    catalog_earned: 82.0
    catalog_earned_first_party: 24.0
    catalog_gap: 33.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 77.0
    developer_ergonomics: 72.7
    discoverability: 76.8
    operational_transparency: 57.1
  previous_composite: 75.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-kinesis-firehose/amazon-kinesis-firehose-2026-06-20T171717.png
security:
- kind: authentication
  name: Amazon Kinesis Data Firehose Authentication
  slug: amazon-kinesis-firehose-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Kinesis Data Firehose Domain Security
  slug: amazon-kinesis-firehose-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Kinesis Data Firehose Vulnerability Disclosure
  slug: amazon-kinesis-firehose-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Kinesis Data Firehose Trust Center
  slug: amazon-kinesis-firehose-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 3
skills:
- name: amazon-kinesis-firehose-create-delivery-stream
  slug: amazon-kinesis-firehose-create-delivery-stream
  url: https://artifacts.apis.io/amazon-kinesis-firehose/skills/amazon-kinesis-firehose-create-delivery-stream.md
- name: amazon-kinesis-firehose-manage-encryption
  slug: amazon-kinesis-firehose-manage-encryption
  url: https://artifacts.apis.io/amazon-kinesis-firehose/skills/amazon-kinesis-firehose-manage-encryption.md
- name: amazon-kinesis-firehose-put-records
  slug: amazon-kinesis-firehose-put-records
  url: https://artifacts.apis.io/amazon-kinesis-firehose/skills/amazon-kinesis-firehose-put-records.md
slug: amazon-kinesis-firehose
tags:
- Analytics
- Amazon Web Services
- Data Delivery
- Streaming
use_cases:
- description: Stream application and infrastructure logs to Amazon OpenSearch Service for real-time analysis.
  name: Log Analytics
- description: Capture website clickstream data and deliver to data lakes for behavioral analysis.
  name: Clickstream Analytics
- description: Ingest IoT device telemetry into S3 or Redshift for analytics and reporting.
  name: IoT Data Ingestion
- description: Stream security events and logs to SIEM systems like Splunk for threat detection.
  name: Security Analytics
website: https://aws.amazon.com/firehose/
---
