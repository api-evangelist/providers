---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Google Quantum AI Agentic Access
  operation_count: 27
  slug: google-quantum-ai-agentic-access
  summary_line: 27 operations · 12 acting
api_count: 1
apis:
- description: Cirq is an Apache 2.0 Python framework for designing, manipulating, simulating, and executing Noisy Intermediate-Scale Quantum (NISQ) circuits. Cirq is the canonical client library for Google's Quantu
  name: Cirq
  slug: cirq
- description: qsim is a high-performance C++ state-vector simulator with a Python (qsimcirq) binding that plugs directly into Cirq. It is optimised for AVX/AVX-512, CUDA, and cuQuantum backends and is the default c
  name: qsim
  slug: qsim
- description: OpenFermion is an Apache 2.0 library for translating quantum chemistry and materials science problems (electronic structure, fermionic operators, second quantisation) into quantum circuits suitable fo
  name: OpenFermion
  slug: openfermion
- description: Stim is a fast stabilizer-circuit simulator and detector-error-model toolchain that underpins Google Quantum AI's quantum error-correction work, including the Willow surface-code experiments. It expos
  name: Stim
  slug: stim
- description: Qualtran provides abstractions (Bloqs) for expressing, decomposing, and resource-estimating fault-tolerant quantum algorithms. It is Google Quantum AI's framework for reasoning about future error-corr
  name: Qualtran
  slug: qualtran
- description: TensorFlow Quantum (TFQ) is a hybrid quantum-classical machine learning library that integrates Cirq circuits as differentiable layers inside TensorFlow/Keras pipelines. Maintained jointly by Google Q
  name: TensorFlow Quantum
  slug: tensorflow-quantum
- description: ReCirq is a research-grade collection of reproducible Cirq experiments and applications published by Google Quantum AI, covering Fermi-Hubbard simulations, quantum chemistry benchmarks, OTOC measureme
  name: ReCirq
  slug: recirq
- description: Tesseract is a search-based maximum-likelihood decoder for quantum error correction that accompanies Stim. It targets surface-code and color-code decoding workloads used in Willow-era QEC demonstratio
  name: Tesseract Decoder
  slug: tesseract-decoder
- description: Unitary is an API library for adding quantum behaviours (superposition, entanglement, measurement) into classical games and interactive software, used in Google Quantum AI's educational outreach work.
  name: Unitary
  slug: unitary
- baseURL: https://quantum.googleapis.com
  baseurl_source: declared
  description: Periodic device performance snapshots.
  name: Google Quantum AI Calibrations API
  phrasing_intents:
  - id: ListQuantumCalibrations
    intent: List a processor's calibration snapshots
    question: What calibrations has a processor had over time?
  - id: GetQuantumCalibration
    intent: Get one calibration snapshot
    question: What were the parameters of a single calibration?
  phrasing_ops: 2
  slug: google-quantum-ai-calibrations-api
- baseURL: https://quantum.googleapis.com
  baseurl_source: declared
  description: Executions of a program against a processor or simulator backend.
  name: Google Quantum AI Jobs API
  phrasing_intents:
  - id: CreateQuantumJob
    intent: Submit a quantum job
    question: How do I run a quantum program on a processor?
  - id: ListQuantumJobs
    intent: List jobs in a quantum program
    question: Which jobs have I submitted to a quantum program?
  - id: GetQuantumJob
    intent: Get a quantum job
    question: What state is a particular quantum job in?
  - id: UpdateQuantumJob
    intent: Update a quantum job's labels or description
    question: Can I change the priority of a queued quantum job?
  - id: DeleteQuantumJob
    intent: Delete a quantum job and its results
    question: Can I delete a quantum job and its results?
  - id: CancelQuantumJob
    intent: Cancel a queued or running quantum job
    question: Can I cancel a quantum job that is still queued?
  - id: ListQuantumJobEvents
    intent: List lifecycle events for a quantum job
    question: What events have been emitted for a quantum job?
  phrasing_ops: 7
  slug: google-quantum-ai-jobs-api
- baseURL: https://quantum.googleapis.com
  baseurl_source: declared
  description: Quantum processing units (Willow, Sycamore-class) available to the project.
  name: Google Quantum AI Processors API
  phrasing_intents:
  - id: ListQuantumProcessors
    intent: List quantum processors available to my project
    question: Which quantum processors can my Google Cloud project access?
  - id: GetQuantumProcessor
    intent: Get a quantum processor's device specification
    question: What are the current device specs of a specific quantum processor?
  phrasing_ops: 2
  slug: google-quantum-ai-processors-api
- baseURL: https://quantum.googleapis.com
  baseurl_source: declared
  description: Hardware-compatible circuits uploaded to a Google Cloud project.
  name: Google Quantum AI Programs API
  phrasing_intents:
  - id: CreateQuantumProgram
    intent: Upload a quantum program
    question: How do I upload a quantum circuit as a program?
  - id: ListQuantumPrograms
    intent: List quantum programs in a project
    question: Which quantum programs have I uploaded to my project?
  - id: GetQuantumProgram
    intent: Get a quantum program
    question: What code is in a particular quantum program?
  - id: UpdateQuantumProgram
    intent: Update a quantum program's labels or description
    question: Can I change the description of an existing quantum program?
  - id: DeleteQuantumProgram
    intent: Delete a quantum program
    question: How do I delete a quantum program?
  phrasing_ops: 5
  slug: google-quantum-ai-programs-api
- baseURL: https://quantum.googleapis.com
  baseurl_source: declared
  description: Processor time-slot reservations and budgets.
  name: Google Quantum AI Reservations API
  phrasing_intents:
  - id: CreateQuantumReservation
    intent: Reserve a future time window on a processor
    question: How do I reserve a block of time on a quantum processor for my team?
  - id: ListQuantumReservations
    intent: List reservations on a processor
    question: Which time slots on my processor are already reserved?
  - id: GetQuantumReservation
    intent: Get a processor reservation
    question: What are the start and end times of a specific reservation?
  - id: UpdateQuantumReservation
    intent: Change a reservation's window or users
    question: Can I move a reservation to a different time slot?
  - id: DeleteQuantumReservation
    intent: Delete an upcoming reservation
    question: How do I cancel a reservation I scheduled for the future?
  - id: CancelQuantumReservation
    intent: Cancel an in-progress reservation
    question: How do I free up the remaining time on a reservation that's already in progress?
  - id: ListQuantumTimeSlots
    intent: List a processor's open and reserved time slots
    question: What time slots are open on my processor right now?
  - id: ListQuantumReservationBudgets
    intent: List a project's quantum reservation budgets
    question: What quantum reservation budgets have been allocated to my project?
  phrasing_ops: 10
  slug: google-quantum-ai-reservations-api
- baseURL: https://quantum.googleapis.com
  baseurl_source: declared
  description: Measurement results returned by completed jobs.
  name: Google Quantum AI Results API
  phrasing_intents:
  - id: GetQuantumResult
    intent: Get the measurement results of a quantum job
    question: How do I read the measurement results of a quantum job I ran?
  phrasing_ops: 1
  slug: google-quantum-ai-results-api
artifact_total: 71
collections:
- collection_type: postman
  name: Google Quantum Engine Calibrations API
  slug: postman-google-quantum-ai-calibrations-api
- collection_type: postman
  name: Google Quantum Engine Calibrations Jobs API
  slug: postman-google-quantum-ai-jobs-api
- collection_type: postman
  name: Google Quantum Engine Calibrations Processors API
  slug: postman-google-quantum-ai-processors-api
- collection_type: postman
  name: Google Quantum Engine Calibrations Programs API
  slug: postman-google-quantum-ai-programs-api
- collection_type: postman
  name: Google Quantum Engine Calibrations Reservations API
  slug: postman-google-quantum-ai-reservations-api
- collection_type: postman
  name: Google Quantum Engine Calibrations Results API
  slug: postman-google-quantum-ai-results-api
- collection_type: open
  name: Google Quantum Engine Calibrations API
  slug: open-google-quantum-ai-calibrations-api
- collection_type: open
  name: Google Quantum Engine Calibrations Jobs API
  slug: open-google-quantum-ai-jobs-api
- collection_type: open
  name: Google Quantum Engine Calibrations Processors API
  slug: open-google-quantum-ai-processors-api
- collection_type: open
  name: Google Quantum Engine Calibrations Programs API
  slug: open-google-quantum-ai-programs-api
- collection_type: open
  name: Google Quantum Engine Calibrations Reservations API
  slug: open-google-quantum-ai-reservations-api
- collection_type: open
  name: Google Quantum Engine Calibrations Results API
  slug: open-google-quantum-ai-results-api
- collection_type: open
  name: Google Quantum Engine API
  slug: open-quantum-engine-api
common:
- group: design
  href: https://artifacts.apis.io/google-quantum-ai/rules/google-quantum-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/google-quantum-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/google-quantum-ai/rules/google-quantum-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-quantum-ai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-quantum-ai/vocabulary/google-quantum-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-quantum-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-quantum-ai/data-model/google-quantum-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-quantum-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-quantum-ai/conformance/google-quantum-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-quantum-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/google-quantum-ai/hosts/google-quantum-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-quantum-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-quantum-ai/integrations/google-quantum-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-quantum-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-quantum-ai/packages/google-quantum-ai-packages.yml
  title: ''
  type: Packages
  url: packages/google-quantum-ai-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://quantumai.google/cirq/dev/support
- group: operate
  title: ''
  type: Roadmap
  url: https://quantumai.google/roadmap
- group: docs
  title: ''
  type: APIReference
  url: https://quantumai.google/reference/cc/qsim
- group: company
  title: ''
  type: Website
  url: https://www.quantumai.google/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-quantum-ai/overview
- group: agent
  href: https://artifacts.apis.io/google-quantum-ai/agentic-access/google-quantum-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-quantum-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-quantum-ai/security/google-quantum-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-quantum-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-quantum-ai/authentication/google-quantum-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-quantum-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-quantum-ai/scopes/google-quantum-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-quantum-ai-scopes.yml
- group: start
  title: Google Quantum AI Portal
  type: Portal
  url: https://quantumai.google/
- group: docs
  title: Cirq Documentation
  type: Documentation
  url: https://quantumai.google/cirq
- group: docs
  title: Open Source Software
  type: Documentation
  url: https://quantumai.google/software
- group: docs
  title: Quantum Engine API
  type: Documentation
  url: https://quantumai.google/cirq/google/engine
- group: docs
  title: Quantum Computing Service Concepts
  type: Documentation
  url: https://quantumai.google/cirq/google/concepts
- group: docs
  title: Access and Authentication
  type: Documentation
  url: https://quantumai.google/cirq/google/access
- group: start
  title: Install Cirq
  type: GettingStarted
  url: https://quantumai.google/cirq/start/install
- group: start
  title: Cirq Quick Start
  type: GettingStarted
  url: https://quantumai.google/cirq/start/start
- group: start
  title: Cirq Basics Tutorial
  type: GettingStarted
  url: https://quantumai.google/cirq/start/basics
- group: docs
  title: Cirq Python API Reference
  type: Documentation
  url: https://quantumai.google/reference/python/cirq/all_symbols
- group: docs
  title: cirq-google Reference
  type: Documentation
  url: https://quantumai.google/reference/python/cirq_google
- group: docs
  title: qsim Documentation
  type: Documentation
  url: https://quantumai.google/qsim
- group: docs
  title: OpenFermion Documentation
  type: Documentation
  url: https://quantumai.google/openfermion
- group: docs
  title: Our Quantum Computer
  type: Documentation
  url: https://quantumai.google/quantumcomputer
- group: docs
  title: Quantum AI Roadmap
  type: Documentation
  url: https://quantumai.google/roadmap
- group: docs
  title: Research
  type: Documentation
  url: https://quantumai.google/research
- group: start
  title: Willow Early Access Program
  type: Signup
  url: https://quantumai.google/willowearlyaccess
- group: learn
  title: Learning Map
  type: Training
  url: https://quantumai.google/learn/map
- group: learn
  title: Learn Quantum Computing
  type: Training
  url: https://quantumai.google/learn
- group: company
  title: Google Quantum AI on X
  type: Twitter
  url: https://x.com/googlequantumai
- group: learn
  title: Google Quantum AI YouTube
  type: VideoChannel
  url: https://www.youtube.com/@GoogleQuantumAI
- group: build
  title: quantumlib GitHub Organization
  type: GitHubOrganization
  url: https://github.com/quantumlib
- group: build
  title: Cirq
  type: SDKs
  url: https://github.com/quantumlib/Cirq
- group: build
  title: qsim
  type: SDKs
  url: https://github.com/quantumlib/qsim
- group: build
  title: OpenFermion
  type: SDKs
  url: https://github.com/quantumlib/OpenFermion
- group: build
  title: Stim
  type: SDKs
  url: https://github.com/quantumlib/Stim
- group: build
  title: Qualtran
  type: SDKs
  url: https://github.com/quantumlib/qualtran
- group: build
  title: ReCirq
  type: CodeExamples
  url: https://github.com/quantumlib/ReCirq
- group: build
  title: Tesseract Decoder
  type: Tools
  url: https://github.com/quantumlib/tesseract-decoder
- group: build
  title: Unitary
  type: SDKs
  url: https://github.com/quantumlib/unitary
- group: build
  title: Chromobius
  type: Tools
  url: https://github.com/quantumlib/chromobius
- group: build
  title: TypedUnits
  type: SDKs
  url: https://github.com/quantumlib/TypedUnits
- group: build
  title: TensorFlow Quantum
  type: SDKs
  url: https://github.com/tensorflow/quantum
- group: build
  title: Cirq on PyPI
  type: PackageURL
  url: https://pypi.org/project/cirq/
- group: build
  title: cirq-google on PyPI
  type: PackageURL
  url: https://pypi.org/project/cirq-google/
- group: build
  title: qsimcirq on PyPI
  type: PackageURL
  url: https://pypi.org/project/qsimcirq/
- group: build
  title: OpenFermion on PyPI
  type: PackageURL
  url: https://pypi.org/project/openfermion/
- group: build
  title: Stim on PyPI
  type: PackageURL
  url: https://pypi.org/project/stim/
- group: operate
  title: Cirq Users Mailing List
  type: Forums
  url: https://groups.google.com/g/cirq
- group: operate
  title: Cirq on Quantum Computing Stack Exchange
  type: Forums
  url: https://quantumcomputing.stackexchange.com/questions/tagged/cirq
- group: commercial
  title: Google Cloud Terms of Service
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: Google Privacy Policy
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: Google Cloud Status
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: Cirq Release Notes
  type: ChangeLog
  url: https://github.com/quantumlib/Cirq/releases
- group: commercial
  title: Apache 2.0 License
  type: License
  url: https://github.com/quantumlib/Cirq/blob/main/LICENSE
- group: learn
  title: Quantum Error Correction on Coursera
  type: Courses
  url: https://www.coursera.org/learn/quantum-error-correction
- group: commercial
  href: https://artifacts.apis.io/google-quantum-ai/plans/google-quantum-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-quantum-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-quantum-ai/rate-limits/google-quantum-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-quantum-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-quantum-ai/finops/google-quantum-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/google-quantum-ai-finops.yml
created: '2026-05-25T00:00:00.000Z'
description: Google Quantum AI is Google's quantum-computing research and engineering arm, building superconducting quantum processors (most recently the Willow chip with below-threshold quantum error correction) and the open software stack that runs on them. The team operates the Quantum Computing Service via the Quantum Engine API (quantum.googleapis.com, v1alpha1), accessed primarily through the cirq-google Python client. Google Quantum AI also stewards a portfolio of Apache 2.0 open-source quantum software — Cirq, qsim, OpenFermion, Stim, Qualtran, TensorFlow Quantum, ReCirq, Tesseract, and Unitary — published under the quantumlib GitHub organisation, plus the Willow Early Access Program for sponsored researcher access to current hardware.
examples:
- key_count: 2
  name: Quantum Engine Create Job Example
  slug: quantum-engine-create-job-example
- key_count: 2
  name: Quantum Engine Create Program Example
  slug: quantum-engine-create-program-example
- key_count: 2
  name: Quantum Engine List Processors Example
  slug: quantum-engine-list-processors-example
features:
- Willow superconducting quantum processor with below-threshold quantum error correction
- Quantum Engine REST/gRPC API (quantum.googleapis.com, v1alpha1) for program, job, processor, reservation, and calibration management
- cirq-google as the canonical client (QuantumEngineServiceClient) wrapping the gRPC service
- Cirq Python framework v1.6.x for NISQ circuit design, simulation, and execution
- qsim high-performance state-vector simulator with CUDA + cuQuantum acceleration
- OpenFermion for quantum chemistry and materials simulation
- Stim stabilizer simulator and Tesseract decoder for surface-code QEC
- Qualtran for fault-tolerant algorithm authoring and resource estimation
- TensorFlow Quantum for hybrid quantum-classical machine learning
- ReCirq library of reproducible research experiments
- Willow Early Access Program for sponsored researcher access to the latest hardware
- Google Cloud IAM / Application Default Credentials for authentication
- Cirq integrations for AQT, IonQ, Pasqal, and Rigetti via dedicated subpackages
- Quantum Virtual Machine (QVM) including the willow_pink target for noise-aware local simulation
- Coursera "Quantum Error Correction" course produced with Google Quantum AI
- Unitary game-development library for educational quantum applications
- All Google Quantum AI open-source software is Apache 2.0 licensed
finops:
- has_sources: true
  method: generated
  name: Google Quantum AI Finops
  primary_unit: processor-minute
  service_category: Quantum Computing
  slug: google-quantum-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-quantum-ai.png
json_schemas:
- name: ListQuantumCalibrationsResponse
  property_count: 2
  slug: google-quantum-ai-list-quantum-calibrations-response
- name: ListQuantumProcessorsResponse
  property_count: 2
  slug: google-quantum-ai-list-quantum-processors-response
- name: ListQuantumReservationBudgetsResponse
  property_count: 2
  slug: google-quantum-ai-list-quantum-reservation-budgets-response
- name: ListQuantumReservationGrantsResponse
  property_count: 2
  slug: google-quantum-ai-list-quantum-reservation-grants-response
- name: ListQuantumReservationsResponse
  property_count: 2
  slug: google-quantum-ai-list-quantum-reservations-response
- name: ListQuantumTimeSlotsResponse
  property_count: 2
  slug: google-quantum-ai-list-quantum-time-slots-response
- name: QuantumCalibration
  property_count: 3
  slug: google-quantum-ai-quantum-calibration
- name: QuantumJob
  property_count: 9
  slug: google-quantum-ai-quantum-job
- name: QuantumProcessor
  property_count: 6
  slug: google-quantum-ai-quantum-processor
- name: QuantumProgram
  property_count: 7
  slug: google-quantum-ai-quantum-program
- name: QuantumReservationGrant
  property_count: 4
  slug: google-quantum-ai-quantum-reservation-grant
- name: QuantumReservation
  property_count: 4
  slug: google-quantum-ai-quantum-reservation
- name: QuantumResult
  property_count: 2
  slug: google-quantum-ai-quantum-result
jsonld:
- class_count: 27
  name: Google Quantum Ai Context
  property_count: 5
  slug: google-quantum-ai-context
layout: provider
modified: '2026-05-25'
name: Google Quantum AI
nav: Providers
network: true
overview: 'Google Quantum AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Calibrations API, Jobs API, Processors API, and 12 more. Tagged areas include Quantum Computing, Quantum, Hardware, NISQ, and Error Correction.


  The Google Quantum AI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Quantum AI''s developer surface includes support, API reference, authentication, developer portal, documentation, getting-started guide, signup flow, and 59 more developer resources.'
plans:
- name: Google Quantum AI Plans Pricing
  plan_count: 3
  slug: google-quantum-ai-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: Google Quantum AI Rate Limits
  slug: google-quantum-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Quantum AI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-quantum-ai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Google Quantum AI API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 4
  slug: google-quantum-ai-rules
scopes:
- name: Google Quantum AI Scopes
  scope_count: 1
  slug: google-quantum-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.83
  coverage:
    artifact_dirs: 33
    catalog_earned: 72.0
    catalog_earned_first_party: 8.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 68.9
    developer_ergonomics: 70.9
    discoverability: 57.1
    operational_transparency: 57.1
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-quantum-ai/google-quantum-ai-2026-06-20T182227.png
security:
- kind: authentication
  name: Google Quantum AI Authentication
  slug: google-quantum-ai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Quantum AI Domain Security
  slug: google-quantum-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: google-quantum-ai
tags:
- Quantum Computing
- Quantum
- Hardware
- NISQ
- Error Correction
- Willow
- Sycamore
- Cirq
- Quantum Engine
- Superconducting Qubits
- Google Cloud
website: https://www.quantumai.google/
---
