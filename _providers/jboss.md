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
    agentic_access: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: RESTful management API for JBoss Enterprise Application Platform (EAP) administration and monitoring of server configuration, deployments, and runtime state.
  name: JBoss EAP Management API
  slug: jboss-eap-management-api
- description: RESTful interface for WildFly (the community version of JBoss EAP) server management, deployments, and runtime configuration.
  name: WildFly REST API
  slug: wildfly-rest-api
- description: REST API for distributed in-memory caching with JBoss Data Grid (Red Hat Data Grid), based on the Infinispan project.
  name: JBoss Data Grid REST API
  slug: jboss-data-grid-rest-api
- description: Administration REST API for Keycloak identity and access management, supporting OAuth2, OpenID Connect, and SAML for SSO scenarios.
  name: Keycloak Admin REST API
  slug: keycloak-admin-rest-api
- description: REST DSL for Apache Camel integration in JBoss Fuse, enabling definition of REST endpoints and routes for enterprise integration patterns.
  name: JBoss Fuse REST DSL
  slug: jboss-fuse-rest-dsl
- description: JBoss API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: JBoss API
  slug: jboss-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/jboss/rules/jboss-rules.yml
  title: ''
  type: Spectral
  url: rules/jboss-rules.yml
- group: design
  href: https://artifacts.apis.io/jboss/json-ld/jboss-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jboss-context.jsonld
- group: design
  href: https://artifacts.apis.io/jboss/vocabulary/jboss-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jboss-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jboss/data-model/jboss-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jboss-data-model.yml
- group: auth
  href: https://artifacts.apis.io/jboss/security/jboss-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/jboss-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/jboss/conformance/jboss-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jboss-conformance.yml
- group: auth
  href: https://artifacts.apis.io/jboss/well-known/jboss-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jboss-www-security.txt
- group: agent
  href: https://artifacts.apis.io/jboss/well-known/jboss-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jboss-well-known.yml
- group: other
  href: https://artifacts.apis.io/jboss/hosts/jboss-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jboss-hosts.yml
- group: other
  href: https://artifacts.apis.io/jboss/vendors/jboss-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/jboss-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/jboss/plans/jboss-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jboss-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jboss/rate-limits/jboss-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jboss-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jboss/finops/jboss-finops.yml
  title: ''
  type: FinOps
  url: finops/jboss-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.redhat.com/en/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.redhat.com/en/rss/blog
- group: auth
  href: https://artifacts.apis.io/jboss/security/jboss-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jboss-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jboss/security/jboss-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jboss-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://developers.redhat.com/products/eap/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.jboss.org/get-started/
- group: company
  title: ''
  type: Blog
  url: https://www.jboss.org/posts/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jbossas
- group: operate
  title: ''
  type: Support
  url: https://access.redhat.com/support/
- group: company
  title: ''
  type: Website
  url: https://www.jboss.org
coverage:
  detail: Documentation pages exist but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.wildfly.org/
  - status: 200
    url: https://www.keycloak.org/docs/latest/server_development/#admin-rest-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-01-15'
description: JBoss is a division of Red Hat providing open source middleware and application server technologies for enterprise Java workloads. The JBoss product portfolio includes JBoss EAP (Enterprise Application Platform), the WildFly community application server, JBoss Data Grid (Red Hat Data Grid), Keycloak identity and access management, and JBoss Fuse integration platform built on Apache Camel. These projects power Jakarta EE deployments, single sign-on, distributed caching, and microservices integration in enterprise environments.
finops:
- has_sources: false
  method: generated
  name: JBoss Finops
  primary_unit: request
  service_category: API
  slug: jboss-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jboss.png
json_schemas:
- name: PostTodoBackendRequest
  property_count: 1
  slug: jboss-post-todo-backend-request
jsonld:
- class_count: 1
  name: Jboss Context
  property_count: 1
  slug: jboss-context
layout: provider
modified: '2026-10-06'
name: JBoss
nav: Providers
network: true
overview: 'JBoss is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including EAP Management API, Keycloak Admin REST API, and 4 more. Tagged areas include Application Server, Cloud-Native, Enterprise, Jakarta EE, and Java EE.


  The JBoss catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JBoss'' developer surface includes engineering blog, developer portal, getting-started guide, support, and 19 more developer resources.'
plans:
- name: JBoss Plans Pricing
  plan_count: 3
  slug: jboss-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: JBoss Rate Limits
  slug: jboss-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: JBoss API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 1
  slug: jboss-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 30.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.53
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.2
    catalog_earned_first_party: 0.0
    catalog_gap: 57.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.1
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 29.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jboss/jboss-2026-06-20T183710.png
security:
- kind: domain-security
  name: JBoss Domain Security
  slug: jboss-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: JBoss Vulnerability Disclosure
  slug: jboss-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jboss
tags:
- Application Server
- Cloud-Native
- Enterprise
- Jakarta EE
- Java EE
- Microservices
- Middleware
- Open Source
- Red Hat
website: https://www.jboss.org
---
