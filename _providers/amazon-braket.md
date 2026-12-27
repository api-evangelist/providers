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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Amazon Braket Agentic Access
  operation_count: 17
  slug: amazon-braket-agentic-access
  summary_line: 17 operations · 9 acting
api_count: 5
apis:
- baseURL: https://braket.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Discover and retrieve details about quantum devices
  name: Amazon Braket Devices API
  phrasing_intents:
  - id: GetDevice
    intent: Get a quantum device
    question: What are the details of a specific quantum device?
  - id: SearchDevices
    intent: Search quantum devices
    question: Which quantum devices match a given filter?
  phrasing_ops: 2
  slug: amazon-braket-devices-api
- baseURL: https://braket.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Manage hybrid quantum-classical jobs
  name: Amazon Braket Jobs API
  phrasing_intents:
  - id: SearchJobs
    intent: Search hybrid quantum jobs
    question: Which Amazon Braket hybrid jobs match a filter?
  - id: CreateJob
    intent: Create a hybrid quantum job
    question: How do I run a hybrid quantum machine learning job on Amazon Braket?
  - id: GetJob
    intent: Get a hybrid quantum job
    question: What is the status and progress of a hybrid job?
  - id: CancelJob
    intent: Cancel a hybrid quantum job
    question: How do I stop a hybrid job that is still running?
  phrasing_ops: 4
  slug: amazon-braket-jobs-api
- baseURL: https://braket.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Submit and manage quantum tasks on QPUs and simulators
  name: Amazon Braket Quantum Tasks API
  phrasing_intents:
  - id: CreateQuantumTask
    intent: Run a quantum circuit on a device
    question: How do I run a quantum circuit on a trapped-ion or superconducting device?
  - id: GetQuantumTask
    intent: Get a quantum task's status and results
    question: Has my quantum task finished and where are the results?
  - id: SearchQuantumTasks
    intent: Search quantum tasks
    question: Which of my quantum tasks failed or were cancelled?
  - id: CancelQuantumTask
    intent: Cancel a quantum task
    question: How do I cancel a quantum task that's still running?
  phrasing_ops: 4
  slug: amazon-braket-quantum-tasks-api
- baseURL: https://braket.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Control QPU and simulator spending
  name: Amazon Braket Spending Limits API
  phrasing_intents:
  - id: CreateSpendingLimit
    intent: Set a spending limit on a quantum device
    question: How do I cap how much I spend on a quantum computer each month?
  - id: SearchSpendingLimits
    intent: Search spending limits
    question: Which spending limits are set on my quantum devices?
  - id: UpdateSpendingLimit
    intent: Change an existing spending limit
    question: Can I raise the spending limit I already set on a device?
  - id: DeleteSpendingLimit
    intent: Delete a spending limit
    question: How do I permanently remove a spending limit so my devices aren't spending capped?
  phrasing_ops: 4
  slug: amazon-braket-spending-limits-api
- baseURL: https://braket.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Manage resource tags
  name: Amazon Braket Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Braket resource
    question: Which tags are attached to a Braket job or device?
  - id: TagResource
    intent: Add tags to a Braket resource
    question: How do I tag a Braket job with custom metadata?
  - id: UntagResource
    intent: Remove tags from a Braket resource
    question: How do I remove a tag from a Braket job?
  phrasing_ops: 3
  slug: amazon-braket-tags-api
artifact_total: 27
collections:
- collection_type: open
  name: Amazon Braket Devices API
  slug: open-amazon-braket-devices-api
- collection_type: open
  name: Amazon Braket Devices Jobs API
  slug: open-amazon-braket-jobs-api
- collection_type: open
  name: Amazon Braket Devices Quantum Tasks API
  slug: open-amazon-braket-quantum-tasks-api
- collection_type: open
  name: Amazon Braket Devices Spending Limits API
  slug: open-amazon-braket-spending-limits-api
- collection_type: open
  name: Amazon Braket Devices Tags API
  slug: open-amazon-braket-tags-api
common:
- group: commercial
  href: https://artifacts.apis.io/amazon-braket/finops/amazon-braket-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-braket-finops.yml
- group: operate
  href: https://artifacts.apis.io/amazon-braket/rate-limits/amazon-braket-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-braket-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-braket/rules/amazon-braket-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-braket-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-braket/rules/amazon-braket-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-braket-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-braket/json-ld/amazon-braket-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-braket-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-braket/vocabulary/amazon-braket-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-braket-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-braket/data-model/amazon-braket-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-braket-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/braket/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  href: https://artifacts.apis.io/amazon-braket/hosts/amazon-braket-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-braket-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-braket/integrations/amazon-braket-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-braket-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-braket/vendors/amazon-braket-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-braket-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-braket/packages/amazon-braket-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-braket-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: commercial
  href: https://artifacts.apis.io/amazon-braket/plans/amazon-braket-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-braket-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/amazon-braket/mcp/amazon-braket-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-braket-mcp.yml
- group: other
  href: https://artifacts.apis.io/amazon-braket/overlays/amazon-braket-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-braket-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-braket/agentic-access/amazon-braket-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-braket-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-braket/security/amazon-braket-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-braket-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-braket/security/amazon-braket-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-braket-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-braket/security/amazon-braket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-braket-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-braket/authentication/amazon-braket-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-braket-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/braket/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/braket/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/braket/pricing/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/braket/faqs/
- group: start
  title: ''
  type: GettingStarted
  url: https://aws.amazon.com/braket/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/quantum-computing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amazon-braket
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/braket/
- group: build
  title: ''
  type: SDK
  url: https://github.com/amazon-braket/amazon-braket-sdk-python
- group: build
  title: ''
  type: Examples
  url: https://github.com/amazon-braket/amazon-braket-examples
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: build
  href: https://artifacts.apis.io/amazon-braket/packages/amazon-braket-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-braket-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-braket/well-known/amazon-braket-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-braket-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-braket/well-known/amazon-braket-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-braket-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-braket/llms/amazon-braket-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-braket-llms.txt
- group: commercial
  href: https://artifacts.apis.io/amazon-braket/terms/amazon-braket-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-braket-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-braket/privacy/amazon-braket-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-braket-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-braket/compliance/amazon-braket-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-braket-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-braket/eligibility/amazon-braket-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-braket-eligibility.yml
created: '2026-03-16'
description: Amazon Braket is a fully managed quantum computing service that helps researchers and developers explore and build quantum algorithms, test them on quantum circuit simulators, and run them on different quantum hardware technologies. Braket provides access to multiple quantum processors from IonQ, Rigetti, QuEra, Oxford Quantum Circuits, and IQM, as well as high-performance quantum circuit simulators. It supports hybrid quantum-classical algorithms through Braket Hybrid Jobs.
examples:
- key_count: 2
  name: Create Hybrid Job Example
  slug: create-hybrid-job-example
- key_count: 2
  name: Create Quantum Task Example
  slug: create-quantum-task-example
- key_count: 2
  name: Search Devices Example
  slug: search-devices-example
finops:
- has_sources: true
  method: derived
  name: Amazon Braket Finops
  primary_unit: shot
  service_category: ''
  slug: amazon-braket-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-braket.png
json_schemas:
- name: Quantum Task
  property_count: 10
  slug: braket-task
json_structures:
- name: Braket Resource Structure
  property_count: 0
  slug: braket-resource-structure
jsonld:
- class_count: 67
  name: Amazon Braket Context
  property_count: 98
  slug: amazon-braket-context
- class_count: 23
  name: context Context
  property_count: 3
  slug: context
layout: provider
modified: '2026-06-20'
name: Amazon Braket
nav: Providers
network: true
overview: 'Amazon Braket is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Devices API, Jobs API, Quantum Tasks API, and 2 more. Tagged areas include Quantum Computing, Quantum Hardware, Hybrid Quantum-Classical, QPU, and Quantum Simulation.


  The Amazon Braket catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Amazon Braket''s developer surface includes support, signup flow, authentication, developer portal, documentation, pricing, FAQ, and 41 more developer resources.'
plans:
- name: Amazon Braket Plans Pricing
  plan_count: 14
  slug: amazon-braket-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 14
  name: Amazon Braket Rate Limits
  slug: amazon-braket-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Braket — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-braket-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Amazon Braket API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: amazon-braket-rules
score:
  band: exemplar
  composite: 73.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.73
  coverage:
    artifact_dirs: 43
    catalog_earned: 89.2
    catalog_earned_first_party: 24.0
    catalog_gap: 25.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 82.5
    developer_ergonomics: 62.8
    discoverability: 80.4
    operational_transparency: 64.3
  previous_composite: 73.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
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
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-braket/amazon-braket-2026-07-25T195944.png
security:
- kind: authentication
  name: Amazon Braket Authentication
  slug: amazon-braket-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Braket Domain Security
  slug: amazon-braket-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Braket Vulnerability Disclosure
  slug: amazon-braket-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Braket Trust Center
  slug: amazon-braket-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-braket
tags:
- Quantum Computing
- Quantum Hardware
- Hybrid Quantum-Classical
- QPU
- Quantum Simulation
- Amazon Web Services
- Research
- HPC
website: https://aws.amazon.com/braket/
---
