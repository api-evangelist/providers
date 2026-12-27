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
    agent_skills: verified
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The Apache Camel Java DSL provides a fluent API for defining integration routes using Enterprise Integration Patterns. Developers define RouteBuilder subclasses to connect Camel components via endpoin
  name: Apache Camel Java DSL API
  slug: apache-camel-java-dsl
- description: The Apache Camel REST DSL provides a concise syntax for exposing and consuming RESTful services within Camel routes. It supports both REST service definition and REST proxy/consumer patterns.
  name: Apache Camel REST DSL API
  slug: apache-camel-rest-dsl
- description: The Apache Camel K Operator exposes a Kubernetes Custom Resource API for deploying and managing Camel integrations as cloud-native serverless workloads on Kubernetes and OpenShift.
  name: Apache Camel K Operator API
  slug: apache-camel-k-operator-api
- description: Apache Camel Quarkus provides native compilation and fast startup of Camel routes on Quarkus, enabling serverless and microservice deployments with Camel's integration components.
  name: Apache Camel Quarkus API
  slug: apache-camel-quarkus-api
artifact_total: 32
common:
- group: commercial
  href: https://artifacts.apis.io/apache-camel/plans/apache-camel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-camel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-camel/rate-limits/apache-camel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-camel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-camel/finops/apache-camel-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-camel-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/camel/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/camel/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/camel/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-camel/security/apache-camel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-camel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-camel/security/apache-camel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-camel-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/camel
- group: docs
  title: ''
  type: Documentation
  url: https://camel.apache.org/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://camel.apache.org/manual/getting-started.html
- group: learn
  title: ''
  type: Tutorials
  url: https://camel.apache.org/manual/camel-example-main.html
- group: operate
  title: ''
  type: Support
  url: https://camel.apache.org/community/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/apache/camel/releases
- group: operate
  title: ''
  type: FAQ
  url: https://camel.apache.org/manual/faq/index.html
- group: build
  title: Java SDK (Maven)
  type: SDKs
  url: https://search.maven.org/artifact/org.apache.camel/camel-core
- group: design
  href: https://artifacts.apis.io/apache-camel/vocabulary/apache-camel-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-camel-vocabulary.yaml
- group: company
  title: ''
  type: Blog
  url: https://camel.apache.org/blog/index.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apache/camel-kit
created: '2025-06-05'
description: Apache Camel is an open-source integration framework developed by the Apache Software Foundation that implements Enterprise Integration Patterns (EIPs) for connecting systems, services, and data. It provides a domain-specific language (DSL) in Java, XML, YAML, and Kotlin for defining routes between components. Camel ships with over 300 components for connecting to messaging systems, databases, cloud services, APIs, and file formats. Camel K extends this with a Kubernetes-native integration runtime and operator with a REST management API.
features:
- description: Implementation of 65+ EIPs including splitter, aggregator, content-based router, message translator, and dead letter channel.
  name: Enterprise Integration Patterns
- description: Pre-built connectors for messaging (Kafka, ActiveMQ, RabbitMQ), cloud (AWS, Azure, GCP), databases, REST, SOAP, and file formats.
  name: 300+ Components
- description: Define routes in Java, XML, YAML, Kotlin, or Groovy DSL with full feature parity across languages.
  name: Multi-DSL Support
- description: Concise DSL for exposing and consuming RESTful services with OpenAPI/Swagger integration.
  name: REST DSL
- description: Deploy Camel integrations as cloud-native serverless workloads on Kubernetes and OpenShift.
  name: Camel K Kubernetes Operator
- description: Native compilation of Camel routes with Quarkus for fast startup and low memory serverless deployments.
  name: Camel Quarkus
- description: Built-in support for 50+ data format conversions including JSON, XML, CSV, Avro, Protobuf, and EDI.
  name: Data Formats
- description: Parameterized route templates for building reusable integration patterns.
  name: Route Templates
- description: Distributed transaction support using the saga pattern with compensating actions.
  name: Saga Pattern
- description: Built-in metrics, tracing (OpenTelemetry), and health check endpoints for Camel routes.
  name: Observability
finops:
- has_sources: false
  method: generated
  name: Apache Camel Finops
  primary_unit: request
  service_category: API
  slug: apache-camel-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-camel.png
integrations:
- description: Camel Kafka component for producing and consuming Kafka topic messages in integration routes.
  name: Apache Kafka
- description: Camel ActiveMQ component for JMS messaging with Apache ActiveMQ Classic and Artemis.
  name: Apache ActiveMQ
- description: Camel AWS components for S3, SQS, SNS, DynamoDB, Lambda, and other AWS services.
  name: AWS Services
- description: Camel K Operator for deploying integrations as native Kubernetes Custom Resources.
  name: Kubernetes
- description: Camel REST DSL generates OpenAPI specifications and can create routes from OpenAPI contracts.
  name: OpenAPI
- description: Camel Spring Boot starter for integrating Camel into Spring Boot applications.
  name: Spring Boot
- description: Camel Quarkus extensions for native compilation and serverless deployment of integration routes.
  name: Quarkus
layout: provider
modified: '2026-04-19'
name: Apache Camel
nav: Providers
network: true
overview: 'Apache Camel is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Apache, Enterprise Integration, Integration, Messaging, and Open Source.


  Apache Camel''s developer surface includes documentation, getting-started guide, support, changelog, FAQ, engineering blog, and 17 more developer resources.'
plans:
- name: Apache Camel Plans Pricing
  plan_count: 3
  slug: apache-camel-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Apache Camel Rate Limits
  slug: apache-camel-rate-limits
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    - against: base
      contribution: 4.99
      facet: open_source
      score: 75.0
      weight: 0.1
    base: 25.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.43
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 48.1
    discoverability: 62.5
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 75.0
  previous_composite: 31.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-camel/apache-camel-2026-06-20T172046.png
security:
- kind: domain-security
  name: Apache Camel Domain Security
  slug: apache-camel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Camel Vulnerability Disclosure
  slug: apache-camel-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-camel
tags:
- Apache
- Enterprise Integration
- Integration
- Messaging
- Open Source
- Routing
use_cases:
- description: Connect disparate enterprise systems including ERP, CRM, databases, and cloud services using EIP patterns.
  name: System Integration
- description: Build lightweight API gateways for routing, transformation, and protocol mediation using the REST DSL.
  name: API Gateway
- description: Implement event-driven integrations with Kafka, ActiveMQ, and other messaging platforms.
  name: Event-Driven Architecture
- description: Build ETL pipelines transforming and routing data between storage systems and data formats.
  name: Data Pipeline
- description: Wire microservices together using Camel K serverless integrations on Kubernetes.
  name: Microservice Integration
- description: Bridge legacy SOAP, FTP, and EDI systems with modern REST and cloud-native services.
  name: Legacy Modernization
website: https://www.apache.org/
---
