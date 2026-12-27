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
api_count: 1
apis:
- description: The Wicket Component API provides the core Java classes for building web UIs. Pages extend WebPage, components extend Panel, Form, Link, Button, and other base classes. The model system uses IModel<T>
  name: Apache Wicket Component API
  slug: apache-wicket-component-api
artifact_total: 19
common:
- group: commercial
  href: https://artifacts.apis.io/apache-wicket/plans/apache-wicket-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-wicket-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-wicket/rate-limits/apache-wicket-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-wicket-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-wicket/finops/apache-wicket-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-wicket-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/wicket/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/wicket/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/wicket/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-wicket/security/apache-wicket-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-wicket-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-wicket/security/apache-wicket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-wicket-domain-security.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/wicket
- group: docs
  title: ''
  type: Documentation
  url: https://wicket.apache.org/learn/
- group: start
  title: ''
  type: Portal
  url: https://wicket.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://wicket.apache.org/start/quickstart.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/apache/wicket/releases
- group: operate
  title: ''
  type: Support
  url: https://wicket.apache.org/help/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: company
  title: ''
  type: Blog
  url: https://wicket.apache.org/atom.xml
- group: commercial
  href: https://artifacts.apis.io/apache-wicket/data-license/apache-wicket-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-wicket-data-license.yml
created: '2026-03-16'
description: Apache Wicket is a component-based web application framework for Java that provides a clean separation of markup and logic with a stateful component model. It enables developers to build web applications using pure Java and HTML, without XML configuration. Wicket's stateful model stores component state on the server side while providing Ajax integration, type-safe page parameters, and deep testability. It is maintained by the Apache Software Foundation.
features:
- description: Server-side stateful component model with automatic state serialization and clustering support.
  name: Stateful Component Model
- description: No JSP, no annotations on HTML, no XML mappings - just Java classes and plain HTML templates.
  name: Pure Java and HTML
- description: Type-safe page parameters using PageParameters with automatic encoding/decoding.
  name: Type-Safe URLs
- description: Built-in Ajax behaviors and components for partial page updates without JavaScript coding.
  name: Ajax Integration
- description: WicketTester class provides comprehensive unit testing without a running servlet container.
  name: Testability
- description: Built-in CSRF protection, authorization strategies, and secure page parameters.
  name: Security
finops:
- has_sources: false
  method: generated
  name: Apache Wicket Finops
  primary_unit: request
  service_category: API
  slug: apache-wicket-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-wicket.png
integrations:
- description: SpringComponentInjector for Spring bean injection into Wicket components.
  name: Spring Framework
- description: CDI/Weld integration for Jakarta EE dependency injection in Wicket.
  name: CDI
- description: Hibernate model integration for domain objects bound to Wicket components.
  name: Hibernate
- description: Wicket Bootstrap library for Bootstrap CSS integration.
  name: Bootstrap
layout: provider
modified: '2026-04-19'
name: Apache Wicket
nav: Providers
network: true
overview: 'Apache Wicket is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Component-Based, Java, Web Applications, Web Framework, and Open Source.


  Apache Wicket''s developer surface includes documentation, developer portal, getting-started guide, release notes, support, engineering blog, and 13 more developer resources.'
plans:
- name: Apache Wicket Plans Pricing
  plan_count: 3
  slug: apache-wicket-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Apache Wicket Rate Limits
  slug: apache-wicket-rate-limits
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: base
      contribution: 2.74
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 22.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 50.0
  previous_composite: 26.0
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
screenshot: https://apis.io/screenshots/apache-wicket/apache-wicket-2026-06-20T172157.png
security:
- kind: domain-security
  name: Apache Wicket Domain Security
  slug: apache-wicket-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Wicket Vulnerability Disclosure
  slug: apache-wicket-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-wicket
tags:
- Component-Based
- Java
- Web Applications
- Web Framework
- Open Source
- AJAX
use_cases:
- description: Complex business applications with rich server-side state management.
  name: Enterprise Java Web Applications
- description: Data entry applications with complex validation and type conversion.
  name: Form-Intensive Applications
- description: CMS backends with hierarchical content management and editorial workflows.
  name: Content Management Systems
website: https://www.apache.org/
---
