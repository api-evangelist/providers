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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Apache Struts Agentic Access
  operation_count: 7
  slug: apache-struts-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- description: The Struts REST Plugin provides a convention-based REST API framework for building RESTful services. It maps HTTP methods to action methods (GET→index/show, POST→create, PUT→update, DELETE→destroy) an
  name: Apache Struts REST Plugin
  slug: apache-struts-rest-plugin
- baseURL_template: http://{host}/{context}
  baseurl_source: spec_template
  description: Generic RESTful resource exposed by the Struts REST plugin
  name: Apache Struts Resource API
  slug: apache-struts-resource-api
artifact_total: 27
collections:
- collection_type: open
  name: Apache Struts REST Plugin resource API
  slug: open-apache-struts-resource-api
- collection_type: open
  name: Apache Struts REST Plugin
  slug: open-apache-struts
common:
- group: commercial
  href: https://artifacts.apis.io/apache-struts/plans/apache-struts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-struts-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-struts/rate-limits/apache-struts-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-struts-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-struts/finops/apache-struts-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-struts-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/struts/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/struts/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/struts/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-struts/agentic-access/apache-struts-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-struts-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-struts/security/apache-struts-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-struts-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-struts/security/apache-struts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-struts-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apache-struts/authentication/apache-struts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apache-struts-authentication.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/struts
- group: docs
  title: ''
  type: Documentation
  url: https://struts.apache.org/documentation.html
- group: start
  title: ''
  type: Portal
  url: https://struts.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://struts.apache.org/getting-started/index.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/apache/struts/releases
- group: operate
  title: ''
  type: Support
  url: https://struts.apache.org/support.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: operate
  title: ''
  type: FAQ
  url: https://struts.apache.org/faq.html
- group: company
  title: ''
  type: Blog
  url: https://struts.apache.org/announce.html
created: '2026-03-16'
description: Apache Struts is a free, open-source, MVC framework for creating elegant, modern Java web applications. It provides a clean separation between the model, view, and controller layers with a powerful convention-over-configuration approach, interceptor-based AOP support, type-safe configuration, and built-in REST plugin. Apache Struts is maintained by the Apache Software Foundation and is widely used in enterprise Java web development.
features:
- description: Zero-XML configuration with naming conventions for action and result mapping.
  name: Convention-Over-Configuration
- description: AOP-style interceptors for cross-cutting concerns like validation, logging, and security.
  name: Interceptor Framework
- description: Automatic type conversion between HTTP request parameters and Java types.
  name: Type Conversion
- description: Object-Graph Navigation Language for dynamic data binding and expression evaluation.
  name: OGNL Expression Language
- description: Template composition via Apache Tiles for reusable page layouts.
  name: Tiles Integration
- description: Convention-based REST API support with content type negotiation.
  name: REST Plugin
- description: Native Spring Framework integration for dependency injection.
  name: Spring Integration
finops:
- has_sources: false
  method: generated
  name: Apache Struts Finops
  primary_unit: request
  service_category: API
  slug: apache-struts-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-struts.png
integrations:
- description: Native Spring IoC container integration for dependency injection.
  name: Spring Framework
- description: Hibernate ORM integration for database persistence in action classes.
  name: Hibernate
- description: Template composition framework for reusable page layouts and components.
  name: Apache Tiles
- description: FreeMarker template engine support as an alternative to JSP views.
  name: FreeMarker
- description: Apache Velocity template engine for HTML view rendering.
  name: Velocity
layout: provider
modified: '2026-04-19'
name: Apache Struts
nav: Providers
network: true
overview: 'Apache Struts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Resource API, and 1 more. Tagged areas include Java, MVC, Web Applications, Web Framework, and Open Source.


  The Apache Struts catalog on APIs.io includes 1 Spectral governance ruleset.


  Apache Struts'' developer surface includes authentication, documentation, developer portal, getting-started guide, release notes, support, FAQ, and 14 more developer resources.'
plans:
- name: Apache Struts Plans Pricing
  plan_count: 3
  slug: apache-struts-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Apache Struts Rate Limits
  slug: apache-struts-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Apache Struts API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: apache-struts-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    - against: base
      contribution: 6.2
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.97
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 51.2
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-struts/apache-struts-2026-06-20T172148.png
security:
- kind: authentication
  name: Apache Struts Authentication
  slug: apache-struts-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Apache Struts Domain Security
  slug: apache-struts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Struts Vulnerability Disclosure
  slug: apache-struts-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-struts
tags:
- Java
- MVC
- Web Applications
- Web Framework
- Open Source
use_cases:
- description: Build large-scale Java web applications with clean MVC separation.
  name: Enterprise Java Web Applications
- description: Create REST APIs using the Struts REST plugin with JSON/XML content negotiation.
  name: RESTful Web Services
- description: Complex form processing with server-side validation and type conversion.
  name: Form-Based Applications
website: https://www.apache.org/
---
