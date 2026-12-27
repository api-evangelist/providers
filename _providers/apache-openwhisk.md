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
  band: agent-aware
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Apache OpenWhisk Agentic Access
  operation_count: 24
  slug: apache-openwhisk-agentic-access
  summary_line: 24 operations · 11 acting
api_count: 6
apis:
- baseURL_template: https://{host}/api/v1
  baseurl_source: spec_template
  description: The Actions API from Apache OpenWhisk — 2 operation(s) for actions.
  name: Apache OpenWhisk Actions API
  slug: apache-openwhisk-actions-api
- baseURL_template: https://{host}/api/v1
  baseurl_source: spec_template
  description: The Activations API from Apache OpenWhisk — 2 operation(s) for activations.
  name: Apache OpenWhisk Activations API
  slug: apache-openwhisk-activations-api
- baseURL_template: https://{host}/api/v1
  baseurl_source: spec_template
  description: The Namespaces API from Apache OpenWhisk — 3 operation(s) for namespaces.
  name: Apache OpenWhisk Namespaces API
  slug: apache-openwhisk-namespaces-api
- baseURL_template: https://{host}/api/v1
  baseurl_source: spec_template
  description: The Packages API from Apache OpenWhisk — 2 operation(s) for packages.
  name: Apache OpenWhisk Packages API
  slug: apache-openwhisk-packages-api
- baseURL_template: https://{host}/api/v1
  baseurl_source: spec_template
  description: The Rules API from Apache OpenWhisk — 2 operation(s) for rules.
  name: Apache OpenWhisk Rules API
  slug: apache-openwhisk-rules-api
- baseURL_template: https://{host}/api/v1
  baseurl_source: spec_template
  description: The Triggers API from Apache OpenWhisk — 2 operation(s) for triggers.
  name: Apache OpenWhisk Triggers API
  slug: apache-openwhisk-triggers-api
artifact_total: 94
collections:
- collection_type: open
  name: Apache OpenWhisk REST Actions API
  slug: open-apache-openwhisk-actions-api
- collection_type: open
  name: Apache OpenWhisk REST Actions Activations API
  slug: open-apache-openwhisk-activations-api
- collection_type: open
  name: Apache OpenWhisk REST Actions Namespaces API
  slug: open-apache-openwhisk-namespaces-api
- collection_type: open
  name: Apache OpenWhisk REST Actions Packages API
  slug: open-apache-openwhisk-packages-api
- collection_type: open
  name: Apache OpenWhisk REST Actions Rules API
  slug: open-apache-openwhisk-rules-api
- collection_type: open
  name: Apache OpenWhisk REST Actions Triggers API
  slug: open-apache-openwhisk-triggers-api
common:
- group: commercial
  href: https://artifacts.apis.io/apache-openwhisk/plans/apache-openwhisk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-openwhisk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-openwhisk/rate-limits/apache-openwhisk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-openwhisk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-openwhisk/finops/apache-openwhisk-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-openwhisk-finops.yml
- group: company
  title: ''
  type: Website
  url: https://apache.org
- group: agent
  href: https://artifacts.apis.io/apache-openwhisk/agentic-access/apache-openwhisk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-openwhisk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-openwhisk/security/apache-openwhisk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-openwhisk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-openwhisk/security/apache-openwhisk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-openwhisk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apache-openwhisk/authentication/apache-openwhisk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apache-openwhisk-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/openwhisk
- group: docs
  title: ''
  type: Documentation
  url: https://openwhisk.apache.org/
- group: design
  href: https://artifacts.apis.io/apache-openwhisk/rules/apache-openwhisk-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-openwhisk-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-openwhisk/vocabulary/apache-openwhisk-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-openwhisk-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/apache-openwhisk/json-ld/apache-openwhisk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-openwhisk-context.jsonld
created: '2026-03-16'
description: Apache OpenWhisk is an open-source serverless cloud platform that executes functions in response to events at any scale. It supports multiple programming languages and provides a rich programming model for creating serverless APIs and event-driven applications.
examples:
- key_count: 9
  name: Apache OpenWhisk Action Example
  slug: apache-openwhisk-action-example
- key_count: 4
  name: Apache OpenWhisk Action Exec Example
  slug: apache-openwhisk-action-exec-example
- key_count: 3
  name: Apache OpenWhisk Action Limits Example
  slug: apache-openwhisk-action-limits-example
- key_count: 4
  name: Apache OpenWhisk Action Request Example
  slug: apache-openwhisk-action-request-example
- key_count: 11
  name: Apache OpenWhisk Activation Example
  slug: apache-openwhisk-activation-example
- key_count: 1
  name: Apache OpenWhisk Activation Ref Example
  slug: apache-openwhisk-activation-ref-example
- key_count: 4
  name: Apache OpenWhisk Activation Response Example
  slug: apache-openwhisk-activation-response-example
- key_count: 5
  name: Apache OpenWhisk Activation Summary Example
  slug: apache-openwhisk-activation-summary-example
- key_count: 2
  name: Apache OpenWhisk Entity Ref Example
  slug: apache-openwhisk-entity-ref-example
- key_count: 2
  name: Apache OpenWhisk Key Value Example
  slug: apache-openwhisk-key-value-example
- key_count: 3
  name: Apache OpenWhisk Namespace Entities Example
  slug: apache-openwhisk-namespace-entities-example
- key_count: 3
  name: Apache OpenWhisk Namespace Limits Example
  slug: apache-openwhisk-namespace-limits-example
- key_count: 9
  name: Apache OpenWhisk Package Example
  slug: apache-openwhisk-package-example
- key_count: 2
  name: Apache OpenWhisk Package Request Example
  slug: apache-openwhisk-package-request-example
- key_count: 7
  name: Apache OpenWhisk Rule Example
  slug: apache-openwhisk-rule-example
- key_count: 2
  name: Apache OpenWhisk Rule Request Example
  slug: apache-openwhisk-rule-request-example
- key_count: 7
  name: Apache OpenWhisk Trigger Example
  slug: apache-openwhisk-trigger-example
- key_count: 2
  name: Apache OpenWhisk Trigger Request Example
  slug: apache-openwhisk-trigger-request-example
features:
- description: Execute stateless functions in response to events without managing infrastructure
  name: Serverless Functions
- description: Supports Node.js, Python, Java, Go, PHP, Ruby, Swift, and custom Docker runtimes
  name: Multi-Language Support
- description: Named event channels that fire actions based on external events
  name: Event Triggers
- description: Compose multiple actions into sequential pipelines
  name: Action Sequences
- description: Pre-built integrations via /whisk.system namespace
  name: Package System
- description: Full REST API for managing all platform resources programmatically
  name: REST API
- description: Custom runtime support via Docker containers for any language
  name: Docker Actions
finops:
- has_sources: false
  method: generated
  name: Apache OpenWhisk Finops
  primary_unit: request
  service_category: API
  slug: apache-openwhisk-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-openwhisk.png
integrations:
- description: Respond to Slack events and slash commands
  name: Slack
- description: Automate workflows based on GitHub repository events
  name: GitHub
- description: Process Kafka message stream events
  name: Apache Kafka
- description: React to CouchDB/Cloudant database changes
  name: Cloudant
- description: Available as IBM Cloud Functions on IBM Cloud
  name: IBM Cloud
- description: Deploy OpenWhisk on Kubernetes using Helm charts
  name: Kubernetes
json_schemas:
- name: ActionExec
  property_count: 4
  slug: apache-openwhisk-action-exec
- name: ActionLimits
  property_count: 3
  slug: apache-openwhisk-action-limits
- name: ActionRequest
  property_count: 4
  slug: apache-openwhisk-action-request
- name: Action
  property_count: 9
  slug: apache-openwhisk-action
- name: ActivationRef
  property_count: 1
  slug: apache-openwhisk-activation-ref
- name: ActivationResponse
  property_count: 4
  slug: apache-openwhisk-activation-response
- name: Activation
  property_count: 11
  slug: apache-openwhisk-activation
- name: ActivationSummary
  property_count: 5
  slug: apache-openwhisk-activation-summary
- name: EntityRef
  property_count: 2
  slug: apache-openwhisk-entity-ref
- name: KeyValue
  property_count: 2
  slug: apache-openwhisk-key-value
- name: NamespaceEntities
  property_count: 3
  slug: apache-openwhisk-namespace-entities
- name: NamespaceLimits
  property_count: 3
  slug: apache-openwhisk-namespace-limits
- name: PackageRequest
  property_count: 2
  slug: apache-openwhisk-package-request
- name: Package
  property_count: 9
  slug: apache-openwhisk-package
- name: RuleRequest
  property_count: 2
  slug: apache-openwhisk-rule-request
- name: Rule
  property_count: 7
  slug: apache-openwhisk-rule
- name: TriggerRequest
  property_count: 2
  slug: apache-openwhisk-trigger-request
- name: Trigger
  property_count: 7
  slug: apache-openwhisk-trigger
json_structures:
- name: Apache OpenWhisk Action Exec Structure
  property_count: 4
  slug: apache-openwhisk-action-exec-structure
- name: Apache OpenWhisk Action Limits Structure
  property_count: 3
  slug: apache-openwhisk-action-limits-structure
- name: Apache OpenWhisk Action Request Structure
  property_count: 4
  slug: apache-openwhisk-action-request-structure
- name: Apache OpenWhisk Action Structure
  property_count: 9
  slug: apache-openwhisk-action-structure
- name: Apache OpenWhisk Activation Ref Structure
  property_count: 1
  slug: apache-openwhisk-activation-ref-structure
- name: Apache OpenWhisk Activation Response Structure
  property_count: 4
  slug: apache-openwhisk-activation-response-structure
- name: Apache OpenWhisk Activation Structure
  property_count: 11
  slug: apache-openwhisk-activation-structure
- name: Apache OpenWhisk Activation Summary Structure
  property_count: 5
  slug: apache-openwhisk-activation-summary-structure
- name: Apache OpenWhisk Entity Ref Structure
  property_count: 2
  slug: apache-openwhisk-entity-ref-structure
- name: Apache OpenWhisk Key Value Structure
  property_count: 2
  slug: apache-openwhisk-key-value-structure
- name: Apache OpenWhisk Namespace Entities Structure
  property_count: 3
  slug: apache-openwhisk-namespace-entities-structure
- name: Apache OpenWhisk Namespace Limits Structure
  property_count: 3
  slug: apache-openwhisk-namespace-limits-structure
- name: Apache OpenWhisk Package Request Structure
  property_count: 2
  slug: apache-openwhisk-package-request-structure
- name: Apache OpenWhisk Package Structure
  property_count: 9
  slug: apache-openwhisk-package-structure
- name: Apache OpenWhisk Rule Request Structure
  property_count: 2
  slug: apache-openwhisk-rule-request-structure
- name: Apache OpenWhisk Rule Structure
  property_count: 7
  slug: apache-openwhisk-rule-structure
- name: Apache OpenWhisk Trigger Request Structure
  property_count: 2
  slug: apache-openwhisk-trigger-request-structure
- name: Apache OpenWhisk Trigger Structure
  property_count: 7
  slug: apache-openwhisk-trigger-structure
jsonld:
- class_count: 18
  name: Apache Openwhisk Context
  property_count: 37
  slug: apache-openwhisk-context
layout: provider
modified: '2026-09-16'
name: Apache OpenWhisk
nav: Providers
network: true
overview: 'Apache OpenWhisk is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Actions API, Activations API, Namespaces API, and 3 more. Tagged areas include Cloud-Native, Event-Driven, Function-as-a-Service, Serverless, and Apache.


  The Apache OpenWhisk catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache OpenWhisk''s developer surface includes authentication, documentation, and 11 more developer resources.'
plans:
- name: Apache OpenWhisk Plans Pricing
  plan_count: 3
  slug: apache-openwhisk-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Apache OpenWhisk Rate Limits
  slug: apache-openwhisk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache OpenWhisk — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: apache-openwhisk-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Apache OpenWhisk API Rules
  rule_count: 17
  severity_counts:
    error: 5
    hint: 0
    info: 4
    warn: 8
  slug: apache-openwhisk-spectral-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 23.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.08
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
    contract_quality: 24.4
    developer_ergonomics: 20.9
    discoverability: 62.5
    operational_transparency: 21.4
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 7
      marker_coverage: 100.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/apache-openwhisk/apache-openwhisk-2026-06-20T172129.png
security:
- kind: authentication
  name: Apache OpenWhisk Authentication
  slug: apache-openwhisk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Apache OpenWhisk Domain Security
  slug: apache-openwhisk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache OpenWhisk Vulnerability Disclosure
  slug: apache-openwhisk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-openwhisk
tags:
- Cloud-Native
- Event-Driven
- Function-as-a-Service
- Serverless
- Apache
- Open Source
- Functions
use_cases:
- description: Build loosely coupled microservices that respond to events
  name: Event-Driven Microservices
- description: Process sensor and device events at scale without infrastructure management
  name: IoT Data Processing
- description: Create REST APIs backed by serverless functions
  name: API Backend
- description: Run periodic jobs using alarm triggers
  name: Scheduled Tasks
- description: Handle Slack, GitHub, and other webhook events
  name: Chatbots & Webhooks
website: https://apache.org
---
