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
- acting_count: 3
  human_in_the_loop: 1
  name: Apache ServiceMix Agentic Access
  operation_count: 9
  slug: apache-servicemix-agentic-access
  summary_line: 9 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://servicemix.example.com/api
  baseurl_source: spec
  description: The Bundles API from Apache ServiceMix — 2 operation(s) for bundles.
  name: Apache ServiceMix Bundles API
  slug: apache-servicemix-bundles-api
- baseURL: https://servicemix.example.com/api
  baseurl_source: spec
  description: The Endpoints API from Apache ServiceMix — 1 operation(s) for endpoints.
  name: Apache ServiceMix Endpoints API
  slug: apache-servicemix-endpoints-api
- baseURL: https://servicemix.example.com/api
  baseurl_source: spec
  description: The Messaging API from Apache ServiceMix — 1 operation(s) for messaging.
  name: Apache ServiceMix Messaging API
  slug: apache-servicemix-messaging-api
- baseURL: https://servicemix.example.com/api
  baseurl_source: spec
  description: The Routes API from Apache ServiceMix — 4 operation(s) for routes.
  name: Apache ServiceMix Routes API
  slug: apache-servicemix-routes-api
artifact_total: 59
collections:
- collection_type: open
  name: Apache ServiceMix REST Bundles API
  slug: open-apache-servicemix-bundles-api
- collection_type: open
  name: Apache ServiceMix REST Bundles Endpoints API
  slug: open-apache-servicemix-endpoints-api
- collection_type: open
  name: Apache ServiceMix REST Bundles Messaging API
  slug: open-apache-servicemix-messaging-api
- collection_type: open
  name: Apache ServiceMix REST Bundles Routes API
  slug: open-apache-servicemix-routes-api
common:
- group: commercial
  href: https://artifacts.apis.io/apache-servicemix/plans/apache-servicemix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-servicemix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-servicemix/rate-limits/apache-servicemix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-servicemix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-servicemix/finops/apache-servicemix-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-servicemix-finops.yml
- group: company
  title: ''
  type: Website
  url: https://apache.org
- group: agent
  href: https://artifacts.apis.io/apache-servicemix/agentic-access/apache-servicemix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-servicemix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-servicemix/security/apache-servicemix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-servicemix-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-servicemix/security/apache-servicemix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-servicemix-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/servicemix
- group: docs
  title: ''
  type: Documentation
  url: https://servicemix.apache.org/
- group: design
  href: https://artifacts.apis.io/apache-servicemix/rules/apache-servicemix-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-servicemix-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-servicemix/vocabulary/apache-servicemix-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-servicemix-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/apache-servicemix/json-ld/apache-servicemix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-servicemix-context.jsonld
created: '2026-03-16'
description: Apache ServiceMix is a flexible, open-source integration container that unifies the features and functionality of Apache ActiveMQ, Camel, CXF, and Karaf into a powerful runtime for building enterprise integration solutions.
examples:
- key_count: 6
  name: Apache ServiceMix Bundle Example
  slug: apache-servicemix-bundle-example
- key_count: 2
  name: Apache ServiceMix Bundle List Example
  slug: apache-servicemix-bundle-list-example
- key_count: 1
  name: Apache ServiceMix Bundle State Request Example
  slug: apache-servicemix-bundle-state-request-example
- key_count: 4
  name: Apache ServiceMix Endpoint Example
  slug: apache-servicemix-endpoint-example
- key_count: 1
  name: Apache ServiceMix Endpoint List Example
  slug: apache-servicemix-endpoint-list-example
- key_count: 5
  name: Apache ServiceMix Queue Example
  slug: apache-servicemix-queue-example
- key_count: 1
  name: Apache ServiceMix Queue List Example
  slug: apache-servicemix-queue-list-example
- key_count: 7
  name: Apache ServiceMix Route Example
  slug: apache-servicemix-route-example
- key_count: 1
  name: Apache ServiceMix Route List Example
  slug: apache-servicemix-route-list-example
features:
- description: Apache Karaf-based OSGi container for modular deployment
  name: OSGi Container
- description: Rich integration routing with 300+ Camel components
  name: Apache Camel Routes
- description: SOAP and REST web service hosting with CXF
  name: Apache CXF
- description: Built-in JMS messaging with Apache ActiveMQ
  name: ActiveMQ Messaging
- description: Dynamic deployment of bundles and routes without restart
  name: Hot Deployment
- description: Support for EIP patterns including routing, transformation, and mediation
  name: Enterprise Patterns
finops:
- has_sources: false
  method: generated
  name: Apache ServiceMix Finops
  primary_unit: request
  service_category: API
  slug: apache-servicemix-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-servicemix.png
integrations:
- description: Core integration framework providing routing and mediation
  name: Apache Camel
- description: SOAP and REST web service framework
  name: Apache CXF
- description: JMS message broker for asynchronous messaging
  name: Apache ActiveMQ
- description: OSGi container and runtime
  name: Apache Karaf
- description: Spring integration for bean management and transactions
  name: Spring Framework
json_schemas:
- name: BundleList
  property_count: 2
  slug: apache-servicemix-bundle-list
- name: Bundle
  property_count: 6
  slug: apache-servicemix-bundle
- name: BundleStateRequest
  property_count: 1
  slug: apache-servicemix-bundle-state-request
- name: EndpointList
  property_count: 1
  slug: apache-servicemix-endpoint-list
- name: Endpoint
  property_count: 4
  slug: apache-servicemix-endpoint
- name: QueueList
  property_count: 1
  slug: apache-servicemix-queue-list
- name: Queue
  property_count: 5
  slug: apache-servicemix-queue
- name: RouteList
  property_count: 1
  slug: apache-servicemix-route-list
- name: Route
  property_count: 7
  slug: apache-servicemix-route
json_structures:
- name: Apache ServiceMix Bundle List Structure
  property_count: 2
  slug: apache-servicemix-bundle-list-structure
- name: Apache ServiceMix Bundle State Request Structure
  property_count: 1
  slug: apache-servicemix-bundle-state-request-structure
- name: Apache ServiceMix Bundle Structure
  property_count: 6
  slug: apache-servicemix-bundle-structure
- name: Apache ServiceMix Endpoint List Structure
  property_count: 1
  slug: apache-servicemix-endpoint-list-structure
- name: Apache ServiceMix Endpoint Structure
  property_count: 4
  slug: apache-servicemix-endpoint-structure
- name: Apache ServiceMix Queue List Structure
  property_count: 1
  slug: apache-servicemix-queue-list-structure
- name: Apache ServiceMix Queue Structure
  property_count: 5
  slug: apache-servicemix-queue-structure
- name: Apache ServiceMix Route List Structure
  property_count: 1
  slug: apache-servicemix-route-list-structure
- name: Apache ServiceMix Route Structure
  property_count: 7
  slug: apache-servicemix-route-structure
jsonld:
- class_count: 9
  name: Apache Servicemix Context
  property_count: 24
  slug: apache-servicemix-context
layout: provider
modified: '2026-09-16'
name: Apache ServiceMix
nav: Providers
network: true
overview: 'Apache ServiceMix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Bundles API, Endpoints API, Messaging API, and 1 more. Tagged areas include Enterprise Integration, ESB, Integration, Messaging, and OSGi.


  The Apache ServiceMix catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache ServiceMix''s developer surface includes documentation and 11 more developer resources.'
plans:
- name: Apache ServiceMix Plans Pricing
  plan_count: 3
  slug: apache-servicemix-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Apache ServiceMix Rate Limits
  slug: apache-servicemix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache ServiceMix — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-servicemix-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Apache ServiceMix API Rules
  rule_count: 13
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 7
  slug: apache-servicemix-spectral-rules
score:
  band: thin
  composite: 28.0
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
    base: 27.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.99
  coverage:
    artifact_dirs: 17
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 52.1
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
screenshot: https://apis.io/screenshots/apache-servicemix/apache-servicemix-2026-06-20T172139.png
security:
- kind: domain-security
  name: Apache ServiceMix Domain Security
  slug: apache-servicemix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache ServiceMix Vulnerability Disclosure
  slug: apache-servicemix-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-servicemix
tags:
- Enterprise Integration
- ESB
- Integration
- Messaging
- OSGi
- Apache
- Open Source
use_cases:
- description: Connect legacy SOAP services with modern REST APIs
  name: Legacy System Integration
- description: Route JMS messages between queues and topics
  name: Message Routing
- description: Orchestrate multiple services into composite workflows
  name: Service Orchestration
- description: Transform between HTTP, JMS, JDBC, and file protocols
  name: Protocol Mediation
website: https://apache.org
---
