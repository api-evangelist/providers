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
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'The Sling Resource API provides RESTful access to JCR content repository nodes via HTTP. Every content node is addressable as a URL, supporting GET, POST, PUT, DELETE, and MOVE operations through the '
  name: Apache Sling Resource API
  slug: apache-sling-resource-api
- description: The Sling Scripting API enables server-side rendering through multiple scripting engines. Scripts are resolved from the content repository based on resource type and selectors, supporting HTL (HTML Te
  name: Apache Sling Scripting API
  slug: apache-sling-scripting-api
- description: The Sling Event API provides a job processing and eventing system built on OSGi EventAdmin. It supports distributed job queuing, scheduled job execution, event broadcasting across cluster nodes, and w
  name: Apache Sling Event API
  slug: apache-sling-event-api
artifact_total: 28
common:
- group: commercial
  href: https://artifacts.apis.io/apache-sling/plans/apache-sling-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-sling-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-sling/rate-limits/apache-sling-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-sling-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-sling/finops/apache-sling-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-sling-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/sling/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/sling/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/sling/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-sling/security/apache-sling-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-sling-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-sling/security/apache-sling-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-sling-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/sling-org-apache-sling-api
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/sling
- group: docs
  title: ''
  type: Documentation
  url: https://sling.apache.org/documentation.html
- group: start
  title: ''
  type: Portal
  url: https://sling.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://sling.apache.org/documentation/getting-started.html
- group: company
  title: ''
  type: Blog
  url: https://sling.apache.org/news.html
- group: operate
  title: ''
  type: Support
  url: https://sling.apache.org/project-information/mailing-lists.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: operate
  title: ''
  type: FAQ
  url: https://cwiki.apache.org/confluence/display/SLING/
- group: build
  title: Maven Central Packages
  type: SDKs
  url: https://search.maven.org/search?q=org.apache.sling
- group: commercial
  href: https://artifacts.apis.io/apache-sling/terms/apache-sling-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-sling-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-sling/data-license/apache-sling-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-sling-data-license.yml
created: '2026-03-16'
description: Apache Sling is a RESTful web framework built on top of the Java Content Repository (JCR) standard. It maps HTTP requests to content resources using a resource-oriented URL decomposition model and uses scripts or servlets to render responses, supporting multiple scripting languages including HTL, JSP, Groovy, and server-side JavaScript. Apache Sling forms the foundation of Adobe Experience Manager (AEM) and is an Apache Software Foundation project with 300+ modular OSGi bundles.
features:
- description: Every JCR node is a REST resource accessible via URL with GET, POST, PUT, DELETE operations.
  name: Resource-Oriented REST API
- description: Flexible URL decomposition into resource path, selectors, extension, and suffix for content negotiation.
  name: URL Decomposition
- description: Powerful POST servlet for content CRUD operations, supporting create, modify, delete, move, copy, and import.
  name: SlingPostServlet
- description: Server-side rendering with HTL, JSP, Groovy, FreeMarker, Thymeleaf, and Rhino JavaScript.
  name: Multi-Language Scripting
- description: 300+ modular OSGi bundles with hot-deploy capability and dynamic configuration.
  name: OSGi Modular Architecture
- description: Sling Resource Type system enables component inheritance and script resolution.
  name: Resource Type Hierarchy
- description: Distributed job queue and event system for asynchronous content processing.
  name: Event and Job Processing
- description: Extensible health check system for monitoring Sling instance components.
  name: Health Check Framework
- description: Content distribution bundles for replicating content between Sling instances.
  name: Replication and Distribution
finops:
- has_sources: false
  method: generated
  name: Apache Sling Finops
  primary_unit: request
  service_category: API
  slug: apache-sling-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-sling.png
integrations:
- description: Apache Sling is the foundational framework for Adobe Experience Manager (AEM).
  name: Adobe Experience Manager
- description: JCR implementation providing the content repository backend for Sling.
  name: Apache Jackrabbit Oak
- description: OSGi framework container that hosts Sling bundles and manages the service registry.
  name: Apache Felix
- description: OSGi runtime alternative for deploying Sling-based applications.
  name: Apache Karaf
- description: Maven plugin (slingstart-maven-plugin) and Maven archetypes for Sling development.
  name: Maven
- description: Search integration for indexing JCR content via Sling's indexing framework.
  name: Elasticsearch
layout: provider
modified: '2026-04-19'
name: Apache Sling
nav: Providers
network: true
overview: 'Apache Sling is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Content Management, Java, JCR, OSGi, and REST.


  Apache Sling''s developer surface includes documentation, developer portal, getting-started guide, engineering blog, support, FAQ, and 15 more developer resources.'
plans:
- name: Apache Sling Plans Pricing
  plan_count: 3
  slug: apache-sling-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Apache Sling Rate Limits
  slug: apache-sling-rate-limits
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: base
      contribution: 1.88
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 21.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.7
  coverage:
    artifact_dirs: 11
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 62.5
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 40.0
  previous_composite: 23.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-sling/apache-sling-2026-06-20T172143.png
security:
- kind: domain-security
  name: Apache Sling Domain Security
  slug: apache-sling-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Sling Vulnerability Disclosure
  slug: apache-sling-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-sling
tags:
- Content Management
- Java
- JCR
- OSGi
- REST
- Web Framework
- Open Source
- Adobe Experience Manager
use_cases:
- description: Build REST-based CMS solutions with JCR-backed content repositories.
  name: Content Management Systems
- description: Foundation framework for AEM digital experience platform implementations.
  name: Adobe Experience Manager
- description: Serve structured JSON content via Sling's resource API for headless front-end applications.
  name: Headless CMS
- description: Build OSGi-based Java web applications with RESTful resource routing.
  name: Web Application Framework
- description: Manage and serve digital assets stored in JCR with metadata and rendition support.
  name: Digital Asset Management
website: https://www.apache.org/
---
