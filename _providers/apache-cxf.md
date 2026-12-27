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
    agent_skills: false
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
    openapi_examples: documented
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
  score: 1.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: CXF provides Java APIs for building SOAP (JAX-WS) and REST (JAX-RS) web services with WSDL-first and code-first approaches, WS-* standards support, multiple data bindings (JAXB, Aegis, XMLBeans), plug
  name: Apache CXF
  slug: apache-cxf
artifact_total: 36
common:
- group: commercial
  href: https://artifacts.apis.io/apache-cxf/plans/apache-cxf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-cxf-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-cxf/rate-limits/apache-cxf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-cxf-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-cxf/finops/apache-cxf-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-cxf-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/cxf/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/cxf/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-cxf/security/apache-cxf-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-cxf-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-cxf/security/apache-cxf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-cxf-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://cxf.apache.org/
- group: docs
  title: ''
  type: Documentation
  url: https://cxf.apache.org/docs/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://cxf.apache.org/docs/a-simple-jax-ws-service.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://cxf.apache.org/download.html
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/cxf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/apache-cxf
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/apache-cxf/refs/heads/main/vocabulary/apache-cxf-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/apache-cxf/terms/apache-cxf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-cxf-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-cxf/data-license/apache-cxf-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-cxf-data-license.yml
created: '2026-03-16'
description: Apache CXF is an open-source Java services framework governed by the Apache Software Foundation that helps build and develop web services using JAX-WS (SOAP) and JAX-RS (REST) frontend APIs. It supports contract-first (WSDL) and code-first development, full WS-* standards (WS-Security, WS-ReliableMessaging, WS-Addressing, WS-Policy), multiple transports (HTTP, JMS), and integrates with Spring Framework, OSGi/ServiceMix, and major Java EE servers.
examples:
- key_count: 5
  name: Apache CXF Jaxrs Endpoint Example
  slug: apache-cxf-jaxrs-endpoint-example
- key_count: 7
  name: Apache CXF Jaxws Endpoint Example
  slug: apache-cxf-jaxws-endpoint-example
- key_count: 8
  name: Apache CXF Ws Security Config Example
  slug: apache-cxf-ws-security-config-example
features:
- description: Full JAX-WS implementation for building contract-first and code-first SOAP web services with WSDL support.
  name: JAX-WS SOAP Services
- description: Full JAX-RS implementation for building RESTful services with JSON and XML support and OpenAPI integration.
  name: JAX-RS REST Services
- description: Comprehensive WS-Security support including XML Signature, XML Encryption, SAML tokens, Kerberos, and Username Tokens.
  name: WS-Security
- description: Supports HTTP, Servlet, JMS, In-VM, and local transports for flexible service deployment.
  name: Multiple Transports
- description: wsdl2java generates Java clients and server stubs from WSDL; java2ws generates WSDL and XSD from annotated Java classes.
  name: Code Generation
- description: Deep Spring Framework integration with Spring Boot starters for rapid JAX-WS and JAX-RS service development.
  name: Spring Integration
- description: Supports JAXB 2.x, Aegis, XMLBeans, SDO, and JiBX data bindings for flexible XML/JSON marshalling.
  name: Data Bindings
- description: Implements WS-Addressing, WS-ReliableMessaging, WS-Policy, WS-MetadataExchange, and MTOM for enterprise-grade SOAP.
  name: WS-* Standards
finops:
- has_sources: false
  method: generated
  name: Apache CXF Finops
  primary_unit: request
  service_category: API
  slug: apache-cxf-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-cxf.png
integrations:
- description: CXF provides deep Spring integration including Spring Boot starters for JAX-WS and JAX-RS.
  name: Spring Framework
- description: CXF runs as OSGi bundles in Apache Karaf for modular service deployment.
  name: Apache Karaf / OSGi
- description: CXF services deploy as WAR files or embedded in Tomcat or Jetty servlet containers.
  name: Apache Tomcat / Jetty
- description: CXF uses WSS4J for WS-Security implementation including XML Signature and SAML.
  name: Apache WSS4J
- description: CXF integrates with Swagger/OpenAPI for automatic API documentation of JAX-RS services.
  name: OpenAPI / Swagger
- description: CXF provides a Camel component for integrating web services into Camel routing and mediation flows.
  name: Apache Camel
json_schemas:
- name: JaxRsEndpoint
  property_count: 5
  slug: apache-cxf-jaxrs-endpoint
- name: JaxWsEndpoint
  property_count: 7
  slug: apache-cxf-jaxws-endpoint
- name: WsSecurityConfig
  property_count: 8
  slug: apache-cxf-ws-security-config
json_structures:
- name: Apache CXF Jaxrs Endpoint Structure
  property_count: 5
  slug: apache-cxf-jaxrs-endpoint-structure
- name: Apache CXF Jaxws Endpoint Structure
  property_count: 7
  slug: apache-cxf-jaxws-endpoint-structure
- name: Apache CXF Ws Security Config Structure
  property_count: 8
  slug: apache-cxf-ws-security-config-structure
jsonld:
- class_count: 3
  name: Apache Cxf Context
  property_count: 19
  slug: apache-cxf-context
layout: provider
modified: '2026-04-19'
name: Apache CXF
nav: Providers
network: true
overview: 'Apache CXF is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Apache, JAX-RS, JAX-WS, Java, and Open Source.


  The Apache CXF catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Apache CXF''s developer surface includes developer portal, documentation, getting-started guide, release notes, Stack Overflow tag, and 14 more developer resources.'
plans:
- name: Apache CXF Plans Pricing
  plan_count: 3
  slug: apache-cxf-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Apache CXF Rate Limits
  slug: apache-cxf-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache CXF — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-cxf-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: base
      contribution: 1.65
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 33.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.9
  coverage:
    artifact_dirs: 15
    catalog_earned: 58.3
    catalog_earned_first_party: 0.0
    catalog_gap: 56.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 34.8
    developer_ergonomics: 53.5
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 50.0
  previous_composite: 35.9
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-cxf/apache-cxf-2026-06-20T172051.png
security:
- kind: domain-security
  name: Apache CXF Domain Security
  slug: apache-cxf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache CXF Vulnerability Disclosure
  slug: apache-cxf-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-cxf
tags:
- Apache
- JAX-RS
- JAX-WS
- Java
- Open Source
- REST
- SOAP
- WS-Security
- Web Services
use_cases:
- description: Build and expose SOAP-based service-oriented architecture services in enterprise Java applications.
  name: Enterprise SOA
- description: Create RESTful APIs with JAX-RS annotations, OpenAPI documentation, and JSON/XML serialization.
  name: REST API Development
- description: Wrap or migrate legacy SOAP/WSDL services to REST/JSON while maintaining backward compatibility.
  name: Legacy SOAP Modernization
- description: Use CXF Spring Boot starters to quickly expose JAX-RS or JAX-WS services in microservice architectures.
  name: Spring Boot Microservices
- description: Secure web services with SAML, Kerberos, PKI, or WS-Username Tokens using CXF WSS4J integration.
  name: WS-Security Integration
website: https://www.apache.org/
---
