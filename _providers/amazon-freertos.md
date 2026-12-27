---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Amazon FreeRTOS Agentic Access
  operation_count: 11
  slug: amazon-freertos-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: Over-the-air firmware update management
  name: Amazon FreeRTOS OTA Updates API
  phrasing_intents:
  - id: createOtaUpdate
    intent: Roll out a firmware update to a device group
    question: How do I push a new firmware image over the air to a group of FreeRTOS devices?
  - id: listOtaUpdates
    intent: List over-the-air firmware updates
    question: How do I see all the OTA firmware updates I've created for my devices?
  - id: getOtaUpdate
    intent: Get details of one OTA update
    question: What's the current status of a specific over-the-air update I launched?
  - id: deleteOtaUpdate
    intent: Delete an OTA update
    question: How do I remove an old over-the-air update I no longer need?
  phrasing_ops: 4
  slug: amazon-freertos-ota-updates-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: FreeRTOS software configuration management
  name: Amazon FreeRTOS Software Configurations API
  phrasing_intents:
  - id: createSoftwareConfiguration
    intent: Create a FreeRTOS configuration for a board
    question: How do I set up a FreeRTOS configuration of libraries for my microcontroller board?
  - id: listSoftwareConfigurations
    intent: List FreeRTOS software configurations
    question: Which FreeRTOS software configurations have I saved so far?
  - id: describeSoftwareConfiguration
    intent: Get one FreeRTOS software configuration
    question: What libraries and hardware platform does a particular FreeRTOS configuration use?
  - id: updateSoftwareConfiguration
    intent: Rename or redescribe a software configuration
    question: How do I rename an existing FreeRTOS software configuration?
  - id: deleteSoftwareConfiguration
    intent: Delete a FreeRTOS software configuration
    question: How do I get rid of a FreeRTOS software configuration I don't use anymore?
  phrasing_ops: 5
  slug: amazon-freertos-software-configurations-api
- baseURL: https://iot.amazonaws.com
  baseurl_source: declared
  description: Resource metadata labels
  name: Amazon FreeRTOS Tags API
  phrasing_intents:
  - id: listTagsForResource
    intent: List tags on a FreeRTOS resource
    question: What tags are currently attached to one of my FreeRTOS resources?
  - id: tagResource
    intent: Add or change tags on a resource
    question: How do I add cost or ownership tags to a FreeRTOS resource?
  phrasing_ops: 2
  slug: amazon-freertos-tags-api
arazzos:
- description: Confirm an OTA update exists, delete it with its stream and job, and verify removal.
  name: Amazon FreeRTOS Decommission OTA Update
  slug: amazon-freertos-decommission-ota-update-workflow
- description: Confirm a FreeRTOS software configuration exists, delete it, and verify removal.
  name: Amazon FreeRTOS Decommission Software Configuration
  slug: amazon-freertos-decommission-software-configuration-workflow
- description: Survey existing hardware platforms, create a new FreeRTOS software configuration, and confirm it.
  name: Amazon FreeRTOS Provision Software Configuration
  slug: amazon-freertos-provision-software-configuration-workflow
- description: Create an OTA firmware update, read it back, and branch on its creation status.
  name: Amazon FreeRTOS Roll Out OTA Update
  slug: amazon-freertos-rollout-ota-update-workflow
- description: Resolve a software configuration ARN, apply resource tags, and read them back.
  name: Amazon FreeRTOS Tag Software Configuration
  slug: amazon-freertos-tag-software-configuration-workflow
- description: Read a FreeRTOS software configuration, update its metadata, and confirm the change.
  name: Amazon FreeRTOS Update Software Configuration
  slug: amazon-freertos-update-software-configuration-workflow
artifact_total: 62
collections:
- collection_type: postman
  name: Amazon FreeRTOS Management API
  slug: postman-amazon-freertos
- collection_type: open
  name: Amazon FreeRTOS Management OTA Updates API
  slug: open-amazon-freertos-ota-updates-api
- collection_type: open
  name: Amazon FreeRTOS Management OTA Updates Software Configurations API
  slug: open-amazon-freertos-software-configurations-api
- collection_type: open
  name: Amazon FreeRTOS Management OTA Updates Tags API
  slug: open-amazon-freertos-tags-api
- collection_type: open
  name: Amazon FreeRTOS Management API
  slug: open-amazon-freertos
common:
- group: design
  href: https://artifacts.apis.io/amazon-freertos/rules/amazon-freertos-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-freertos-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-freertos/rules/amazon-freertos-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-freertos-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-freertos/rules/amazon-freertos-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-freertos-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-freertos/vocabulary/amazon-freertos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-freertos-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-freertos/data-model/amazon-freertos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-freertos-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-freertos/conventions/amazon-freertos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-freertos-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-freertos/lifecycle/amazon-freertos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-freertos-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-freertos/errors/amazon-freertos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-freertos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-freertos/conformance/amazon-freertos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-freertos-conformance.yml
- group: other
  href: https://artifacts.apis.io/amazon-freertos/overlays/amazon-freertos-ota-updates-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-freertos-ota-updates-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-freertos/llms/amazon-freertos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-freertos-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-freertos/well-known/amazon-freertos-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-freertos-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-freertos/well-known/amazon-freertos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-freertos-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-freertos/hosts/amazon-freertos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-freertos-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-freertos/vendors/amazon-freertos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-freertos-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-freertos/packages/amazon-freertos-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-freertos-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-freertos/packages/amazon-freertos-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-freertos-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  href: https://artifacts.apis.io/amazon-freertos/plans/amazon-freertos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-freertos-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-freertos/rate-limits/amazon-freertos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-freertos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-freertos/finops/amazon-freertos-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-freertos-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/aws/amazon-freertos/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/aws/amazon-freertos/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/aws/amazon-freertos/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/aws/amazon-freertos/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/aws/amazon-freertos/blob/main/.github/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/aws/amazon-freertos/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/amazon-freertos/agentic-access/amazon-freertos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-freertos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-freertos/security/amazon-freertos-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-freertos-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-freertos/security/amazon-freertos-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-freertos-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-freertos/security/amazon-freertos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-freertos-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-freertos/authentication/amazon-freertos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-freertos-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-freertos/overview
- group: design
  href: https://artifacts.apis.io/amazon-freertos/arazzo/amazon-freertos-decommission-ota-update-workflow.yml
  title: Amazon FreeRTOS Decommission OTA Update
  type: Arazzo
  url: arazzo/amazon-freertos-decommission-ota-update-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-freertos/arazzo/amazon-freertos-decommission-software-configuration-workflow.yml
  title: Amazon FreeRTOS Decommission Software Configuration
  type: Arazzo
  url: arazzo/amazon-freertos-decommission-software-configuration-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-freertos/arazzo/amazon-freertos-provision-software-configuration-workflow.yml
  title: Amazon FreeRTOS Provision Software Configuration
  type: Arazzo
  url: arazzo/amazon-freertos-provision-software-configuration-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-freertos/arazzo/amazon-freertos-rollout-ota-update-workflow.yml
  title: Amazon FreeRTOS Roll Out OTA Update
  type: Arazzo
  url: arazzo/amazon-freertos-rollout-ota-update-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-freertos/arazzo/amazon-freertos-tag-software-configuration-workflow.yml
  title: Amazon FreeRTOS Tag Software Configuration
  type: Arazzo
  url: arazzo/amazon-freertos-tag-software-configuration-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-freertos/arazzo/amazon-freertos-update-software-configuration-workflow.yml
  title: Amazon FreeRTOS Update Software Configuration
  type: Arazzo
  url: arazzo/amazon-freertos-update-software-configuration-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/freertos/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/freertos/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/freertos/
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
  url: https://aws.amazon.com/blogs/iot/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/aws/amazon-freertos
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/iot/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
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
  url: https://stackoverflow.com/questions/tagged/amazon-freertos
- group: design
  href: https://artifacts.apis.io/amazon-freertos/rules/amazon-freertos-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-freertos-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-freertos/vocabulary/amazon-freertos-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-freertos-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-freertos/json-ld/amazon-freertos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-freertos-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-freertos/terms/amazon-freertos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-freertos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-freertos/eligibility/amazon-freertos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-freertos-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-freertos/ai-preferences/amazon-freertos-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-freertos-ai-preferences.yml
created: '2026-03-16'
description: Amazon FreeRTOS is an open source, real-time operating system for microcontrollers that makes it easy to program, deploy, secure, connect, and manage small, low-power edge devices. It extends the FreeRTOS kernel with libraries for secure connectivity, over-the-air updates, and more.
examples:
- key_count: 5
  name: Amazon FreeRTOS Device Example
  slug: amazon-freertos-device-example
- key_count: 5
  name: Amazon FreeRTOS Ota File Example
  slug: amazon-freertos-ota-file-example
- key_count: 10
  name: Amazon FreeRTOS Ota Update Example
  slug: amazon-freertos-ota-update-example
- key_count: 9
  name: Amazon FreeRTOS Software Configuration Example
  slug: amazon-freertos-software-configuration-example
- key_count: 2
  name: Amazon FreeRTOS Tag Example
  slug: amazon-freertos-tag-example
features:
- description: Open-source real-time operating system kernel with preemptive multitasking for microcontrollers.
  name: FreeRTOS Kernel
- description: Over-the-air firmware update delivery with code signing verification and rollback support.
  name: OTA Update Management
- description: TLS 1.2/1.3 encrypted MQTT and HTTP connectivity using AWS IoT Core.
  name: Secure Connectivity
- description: Zero-touch device provisioning using AWS IoT Fleet Provisioning and Just-In-Time Registration.
  name: Device Provisioning
- description: Cryptographic library for secure key storage and operations on embedded devices.
  name: corePKCS11
- description: IPv4/IPv6 TCP/IP networking stack optimized for embedded systems.
  name: FreeRTOS+TCP
- description: Over 100 partner-qualified hardware platforms from major MCU vendors including Espressif, ST, NXP, Renesas.
  name: Qualified Hardware
finops:
- has_sources: true
  method: derived
  name: Amazon FreeRTOS Finops
  primary_unit: annual subscription per lts version
  service_category: ''
  slug: amazon-freertos-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-freertos.png
integrations:
- description: Primary cloud backend for FreeRTOS device messaging, shadow state, and job management.
  name: AWS IoT Core
- description: Extend cloud intelligence to FreeRTOS edge devices for local compute and ML inference.
  name: AWS IoT Greengrass
- description: Register, organize, monitor, and remotely manage FreeRTOS device fleets.
  name: AWS IoT Device Management
- description: Audit and monitor FreeRTOS device security posture for anomalies and policy violations.
  name: AWS IoT Device Defender
- description: Store firmware binaries for OTA update delivery to FreeRTOS devices.
  name: Amazon S3
- description: Manage code signing keys for secure firmware distribution.
  name: AWS KMS
- description: Automate FreeRTOS fleet infrastructure provisioning with infrastructure-as-code templates.
  name: AWS CloudFormation
json_schemas:
- name: Device
  property_count: 5
  slug: amazon-freertos-device
- name: OtaFile
  property_count: 5
  slug: amazon-freertos-ota-file
- name: OtaUpdate
  property_count: 10
  slug: amazon-freertos-ota-update
- name: SoftwareConfiguration
  property_count: 9
  slug: amazon-freertos-software-configuration
- name: Tag
  property_count: 2
  slug: amazon-freertos-tag
json_structures:
- name: Amazon FreeRTOS Device Structure
  property_count: 0
  slug: amazon-freertos-device-structure
- name: Amazon FreeRTOS Ota File Structure
  property_count: 0
  slug: amazon-freertos-ota-file-structure
- name: Amazon FreeRTOS Ota Update Structure
  property_count: 0
  slug: amazon-freertos-ota-update-structure
- name: Amazon FreeRTOS Software Configuration Structure
  property_count: 0
  slug: amazon-freertos-software-configuration-structure
- name: Amazon FreeRTOS Tag Structure
  property_count: 0
  slug: amazon-freertos-tag-structure
jsonld:
- class_count: 5
  name: Amazon Freertos Context
  property_count: 11
  slug: amazon-freertos-context
layout: provider
modified: '2026-05-19'
name: Amazon FreeRTOS
nav: Providers
network: true
overview: 'Amazon FreeRTOS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: OTA Updates API, Software Configurations API, and Tags API. Tagged areas include Amazon Web Services, Embedded Systems, IoT, Microcontrollers, and RTOS.


  The Amazon FreeRTOS catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon FreeRTOS''s developer surface includes signup flow, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 56 more developer resources.'
plans:
- name: Amazon FreeRTOS Plans Pricing
  plan_count: 3
  slug: amazon-freertos-plans-pricing
- name: Amazon FreeRTOS Price Estimates
  plan_count: 0
  slug: amazon-freertos-price-estimates
random_paper: 5
rate_limits:
- limit_count: 5
  name: Amazon FreeRTOS Rate Limits
  slug: amazon-freertos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon FreeRTOS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-freertos-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Amazon FreeRTOS API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: amazon-freertos-rules
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Amazon FreeRTOS API Rules
  rule_count: 35
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 25
  slug: amazon-freertos-spectral-rules
score:
  band: exemplar
  composite: 77.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: base
      contribution: 2.84
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.97
  coverage:
    artifact_dirs: 42
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 82.6
    developer_ergonomics: 70.9
    discoverability: 85.7
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  open_source:
    applies: true
    score: 100.0
  previous_composite: 77.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-freertos/amazon-freertos-2026-06-20T171652.png
security:
- kind: authentication
  name: Amazon FreeRTOS Authentication
  slug: amazon-freertos-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon FreeRTOS Domain Security
  slug: amazon-freertos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon FreeRTOS Vulnerability Disclosure
  slug: amazon-freertos-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon FreeRTOS Trust Center
  slug: amazon-freertos-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-freertos
tags:
- Amazon Web Services
- Embedded Systems
- IoT
- Microcontrollers
- RTOS
use_cases:
- description: Deploy FreeRTOS on industrial sensors for secure cloud connectivity and remote firmware updates.
  name: Industrial IoT Sensors
- description: Build connected home devices with low-power FreeRTOS firmware and AWS IoT integration.
  name: Smart Home Devices
- description: Develop GPS and location tracking devices with FreeRTOS for fleet and supply chain monitoring.
  name: Asset Tracking
- description: Collect vibration, temperature, and current data from FreeRTOS devices for ML-based maintenance prediction.
  name: Predictive Maintenance
- description: Build FDA-validated medical devices with FreeRTOS for remote patient monitoring and diagnostics.
  name: Medical IoT
- description: Deploy smart meters and grid sensors running FreeRTOS for utility data collection and OTA updates.
  name: Energy Management
website: https://aws.amazon.com/freertos/
---
