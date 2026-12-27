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
- acting_count: 7
  human_in_the_loop: 0
  name: Apache Shiro Agentic Access
  operation_count: 10
  slug: apache-shiro-agentic-access
  summary_line: 10 operations · 7 acting
api_count: 1
apis:
- baseURL: https://app.example.com/api
  baseurl_source: spec
  description: The Authentication API from Apache Shiro — 3 operation(s) for authentication.
  name: Apache Shiro Authentication API
  slug: apache-shiro-authentication-api
- baseURL: https://app.example.com/api
  baseurl_source: spec
  description: The Authorization API from Apache Shiro — 2 operation(s) for authorization.
  name: Apache Shiro Authorization API
  slug: apache-shiro-authorization-api
- baseURL: https://app.example.com/api
  baseurl_source: spec
  description: The Cryptography API from Apache Shiro — 1 operation(s) for cryptography.
  name: Apache Shiro Cryptography API
  slug: apache-shiro-cryptography-api
- baseURL: https://app.example.com/api
  baseurl_source: spec
  description: The Sessions API from Apache Shiro — 1 operation(s) for sessions.
  name: Apache Shiro Sessions API
  slug: apache-shiro-sessions-api
- baseURL: https://app.example.com/api
  baseurl_source: spec
  description: The Users API from Apache Shiro — 1 operation(s) for users.
  name: Apache Shiro Users API
  slug: apache-shiro-users-api
artifact_total: 71
collections:
- collection_type: open
  name: Apache Shiro REST Authentication API
  slug: open-apache-shiro-authentication-api
- collection_type: open
  name: Apache Shiro REST Authentication Authorization API
  slug: open-apache-shiro-authorization-api
- collection_type: open
  name: Apache Shiro REST Authentication Cryptography API
  slug: open-apache-shiro-cryptography-api
- collection_type: open
  name: Apache Shiro REST Authentication Sessions API
  slug: open-apache-shiro-sessions-api
- collection_type: open
  name: Apache Shiro REST Authentication Users API
  slug: open-apache-shiro-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/apache-shiro/plans/apache-shiro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-shiro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-shiro/rate-limits/apache-shiro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-shiro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-shiro/finops/apache-shiro-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-shiro-finops.yml
- group: other
  href: https://artifacts.apis.io/apache-shiro/capabilities/apache-shiro-capability-edges.yml
  title: Apache Shiro Business Capability Map
  type: CapabilityMap
  url: capabilities/apache-shiro-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: agent
  href: https://artifacts.apis.io/apache-shiro/agentic-access/apache-shiro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-shiro-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-shiro/security/apache-shiro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-shiro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-shiro/security/apache-shiro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-shiro-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/shiro
- group: docs
  title: ''
  type: Documentation
  url: https://shiro.apache.org/
- group: design
  href: https://artifacts.apis.io/apache-shiro/rules/apache-shiro-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-shiro-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-shiro/vocabulary/apache-shiro-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-shiro-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/apache-shiro/json-ld/apache-shiro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-shiro-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://shiro.apache.org/news
created: '2026-03-16'
description: Apache Shiro is a powerful and easy-to-use Java security framework that performs authentication, authorization, cryptography, and session management. It provides a clean API for securing applications from the smallest mobile applications to the largest enterprise systems.
examples:
- key_count: 3
  name: Apache Shiro Hash Request Example
  slug: apache-shiro-hash-request-example
- key_count: 4
  name: Apache Shiro Hash Result Example
  slug: apache-shiro-hash-result-example
- key_count: 3
  name: Apache Shiro Login Request Example
  slug: apache-shiro-login-request-example
- key_count: 4
  name: Apache Shiro Login Response Example
  slug: apache-shiro-login-response-example
- key_count: 1
  name: Apache Shiro Permission Check Request Example
  slug: apache-shiro-permission-check-request-example
- key_count: 3
  name: Apache Shiro Permission Check Result Example
  slug: apache-shiro-permission-check-result-example
- key_count: 2
  name: Apache Shiro Role List Example
  slug: apache-shiro-role-list-example
- key_count: 6
  name: Apache Shiro Session Example
  slug: apache-shiro-session-example
- key_count: 4
  name: Apache Shiro Token Response Example
  slug: apache-shiro-token-response-example
- key_count: 5
  name: Apache Shiro User Example
  slug: apache-shiro-user-example
- key_count: 2
  name: Apache Shiro User List Example
  slug: apache-shiro-user-list-example
- key_count: 4
  name: Apache Shiro User Request Example
  slug: apache-shiro-user-request-example
features:
- description: Pluggable authentication with username/password, remember-me, and token support
  name: Authentication
- description: Role-based and permission-based access control with wildcard permissions
  name: Authorization
- description: Native session management independent of HTTP containers
  name: Session Management
- description: Password hashing with salt, bcrypt, Argon2, and SHA-256
  name: Cryptography
- description: JDBC, LDAP, properties file, and custom realm support
  name: Multiple Realms
- description: Filter-based web application security with URL pattern matching
  name: Web Integration
- description: AOP and annotation-based security for method-level authorization
  name: Annotations
finops:
- has_sources: false
  method: generated
  name: Apache Shiro Finops
  primary_unit: request
  service_category: API
  slug: apache-shiro-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-shiro.png
integrations:
- description: Shiro Spring integration for bean-level security
  name: Spring Framework
- description: Java EE web filter integration for servlet containers
  name: Jakarta EE
- description: LDAP realm for enterprise user directory authentication
  name: LDAP/Active Directory
- description: Database-backed realm for user and permission storage
  name: JDBC
- description: Distributed session management with Hazelcast
  name: Hazelcast
json_schemas:
- name: HashRequest
  property_count: 3
  slug: apache-shiro-hash-request
- name: HashResult
  property_count: 4
  slug: apache-shiro-hash-result
- name: LoginRequest
  property_count: 3
  slug: apache-shiro-login-request
- name: LoginResponse
  property_count: 4
  slug: apache-shiro-login-response
- name: PermissionCheckRequest
  property_count: 1
  slug: apache-shiro-permission-check-request
- name: PermissionCheckResult
  property_count: 3
  slug: apache-shiro-permission-check-result
- name: RoleList
  property_count: 2
  slug: apache-shiro-role-list
- name: Session
  property_count: 6
  slug: apache-shiro-session
- name: TokenResponse
  property_count: 4
  slug: apache-shiro-token-response
- name: UserList
  property_count: 2
  slug: apache-shiro-user-list
- name: UserRequest
  property_count: 4
  slug: apache-shiro-user-request
- name: User
  property_count: 5
  slug: apache-shiro-user
json_structures:
- name: Apache Shiro Hash Request Structure
  property_count: 3
  slug: apache-shiro-hash-request-structure
- name: Apache Shiro Hash Result Structure
  property_count: 4
  slug: apache-shiro-hash-result-structure
- name: Apache Shiro Login Request Structure
  property_count: 3
  slug: apache-shiro-login-request-structure
- name: Apache Shiro Login Response Structure
  property_count: 4
  slug: apache-shiro-login-response-structure
- name: Apache Shiro Permission Check Request Structure
  property_count: 1
  slug: apache-shiro-permission-check-request-structure
- name: Apache Shiro Permission Check Result Structure
  property_count: 3
  slug: apache-shiro-permission-check-result-structure
- name: Apache Shiro Role List Structure
  property_count: 2
  slug: apache-shiro-role-list-structure
- name: Apache Shiro Session Structure
  property_count: 6
  slug: apache-shiro-session-structure
- name: Apache Shiro Token Response Structure
  property_count: 4
  slug: apache-shiro-token-response-structure
- name: Apache Shiro User List Structure
  property_count: 2
  slug: apache-shiro-user-list-structure
- name: Apache Shiro User Request Structure
  property_count: 4
  slug: apache-shiro-user-request-structure
- name: Apache Shiro User Structure
  property_count: 5
  slug: apache-shiro-user-structure
jsonld:
- class_count: 12
  name: Apache Shiro Context
  property_count: 26
  slug: apache-shiro-context
layout: provider
modified: '2026-05-19'
name: Apache Shiro
nav: Providers
network: true
overview: 'Apache Shiro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Authorization API, Cryptography API, and 2 more. Tagged areas include Authentication, Authorization, Cryptography, Java, and Security.


  The Apache Shiro catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache Shiro''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Apache Shiro Plans Pricing
  plan_count: 3
  slug: apache-shiro-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Apache Shiro Rate Limits
  slug: apache-shiro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache Shiro — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-shiro-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Apache Shiro API Rules
  rule_count: 12
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 6
  slug: apache-shiro-spectral-rules
score:
  band: thin
  composite: 28.5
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
    base: 28.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.45
  coverage:
    artifact_dirs: 19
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
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
screenshot: https://apis.io/screenshots/apache-shiro/apache-shiro-2026-06-20T172141.png
security:
- kind: domain-security
  name: Apache Shiro Domain Security
  slug: apache-shiro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Shiro Vulnerability Disclosure
  slug: apache-shiro-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-shiro
tags:
- Authentication
- Authorization
- Cryptography
- Java
- Security
- Apache
- Open Source
use_cases:
- description: Secure Java web applications with authentication and URL-based access control
  name: Web Application Security
- description: Protect REST APIs with token authentication and permission checks
  name: REST API Security
- description: Stateless JWT authentication for microservice architectures
  name: Microservice Auth
- description: Role-based admin interface with fine-grained permissions
  name: Admin Portal Security
website: https://www.apache.org/
---
