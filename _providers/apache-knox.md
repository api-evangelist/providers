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
    pagination_ratio: false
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Apache Knox Agentic Access
  operation_count: 12
  slug: apache-knox-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- description: The Knox gateway proxies and secures access to Hadoop ecosystem services including HDFS WebHDFS, Hive, HBase REST, YARN, Oozie, Ambari, and Ranger with authentication and authorization enforcement.
  name: Apache Knox Gateway API
  slug: gateway-api
- baseURL: https://localhost:8443/gateway/admin
  baseurl_source: spec
  description: Simple descriptor management
  name: Apache Knox Descriptors API
  slug: apache-knox-descriptors-api
- baseURL: https://localhost:8443/gateway/admin
  baseurl_source: spec
  description: Provider configuration management
  name: Apache Knox Providers API
  slug: apache-knox-providers-api
- baseURL: https://localhost:8443/gateway/admin
  baseurl_source: spec
  description: Gateway topology management
  name: Apache Knox Topologies API
  slug: apache-knox-topologies-api
artifact_total: 52
collections:
- collection_type: open
  name: Apache Knox Admin REST Descriptors API
  slug: open-apache-knox-descriptors-api
- collection_type: open
  name: Apache Knox Admin REST Descriptors Providers API
  slug: open-apache-knox-providers-api
- collection_type: open
  name: Apache Knox Admin REST Descriptors Topologies API
  slug: open-apache-knox-topologies-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/apache-knox/overview
- group: commercial
  href: https://artifacts.apis.io/apache-knox/plans/apache-knox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-knox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-knox/rate-limits/apache-knox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-knox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-knox/finops/apache-knox-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-knox-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/knox/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/knox/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-knox/agentic-access/apache-knox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-knox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-knox/security/apache-knox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-knox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-knox/security/apache-knox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-knox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apache-knox/authentication/apache-knox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apache-knox-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/knox
- group: docs
  title: ''
  type: Documentation
  url: https://knox.apache.org/books/knox-2-0-0/user-guide.html
- group: start
  title: ''
  type: GettingStarted
  url: https://knox.apache.org/books/knox-2-0-0/user-guide.html#Quick+Start
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: design
  title: ''
  type: Versioning
  url: https://knox.apache.org/books/
- group: design
  href: https://artifacts.apis.io/apache-knox/rules/apache-knox-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-knox-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-knox/vocabulary/apache-knox-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-knox-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/apache-knox/data-license/apache-knox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-knox-data-license.yml
created: '2026-03-16'
description: Apache Knox is a REST API and application gateway for the Apache Hadoop ecosystem. It provides a single access point for all REST and HTTP interactions with Apache Hadoop clusters, with authentication, authorization, SSO, and audit capabilities. Governed by the Apache Software Foundation under Apache 2.0.
examples:
- key_count: 6
  name: Admin Api Descriptor Example
  slug: admin-api-descriptor-example
- key_count: 1
  name: Admin Api Descriptor List Example
  slug: admin-api-descriptor-list-example
- key_count: 2
  name: Admin Api Knox Version Example
  slug: admin-api-knox-version-example
- key_count: 3
  name: Admin Api Topology Example
  slug: admin-api-topology-example
- key_count: 1
  name: Admin Api Topology List Example
  slug: admin-api-topology-list-example
features:
- description: Unified gateway for all Hadoop REST services eliminating direct cluster access.
  name: Single Access Point
- description: Kerberos, LDAP, OAuth2, and JWT authentication support.
  name: Authentication
- description: SAML2-based SSO and token-based federation across Hadoop services.
  name: SSO Integration
- description: Fine-grained authorization via Apache Ranger integration.
  name: Authorization
- description: SSL/TLS termination at the gateway for encrypted communication.
  name: SSL/TLS Termination
- description: Automatic service discovery via Ambari and Cloudera Manager integration.
  name: Service Discovery
- description: Dynamic topology configuration without gateway restarts.
  name: Topology Management
- description: Comprehensive audit logs for all gateway interactions.
  name: Audit Logging
finops:
- has_sources: false
  method: generated
  name: Apache Knox Finops
  primary_unit: request
  service_category: API
  slug: apache-knox-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-knox.png
integrations:
- description: WebHDFS REST API proxied and secured through Knox.
  name: Apache Hadoop HDFS
- description: Hive JDBC and REST API access via Knox gateway.
  name: Apache Hive
- description: HBase REST API proxied through Knox with authentication.
  name: Apache HBase
- description: Authorization policy enforcement via Ranger Knox plugin.
  name: Apache Ranger
- description: Ambari REST API proxied through Knox for cluster management.
  name: Apache Ambari
- type: Blog
  url: https://cwiki.apache.org/confluence/display/KNOX/News
json_schemas:
- name: DescriptorList
  property_count: 1
  slug: admin-api-descriptor-list
- name: Descriptor
  property_count: 6
  slug: admin-api-descriptor
- name: KnoxVersion
  property_count: 2
  slug: admin-api-knox-version
- name: TopologyList
  property_count: 1
  slug: admin-api-topology-list
- name: Topology
  property_count: 3
  slug: admin-api-topology
json_structures:
- name: Admin Api Descriptor List Structure
  property_count: 1
  slug: admin-api-descriptor-list-structure
- name: Admin Api Descriptor Structure
  property_count: 6
  slug: admin-api-descriptor-structure
- name: Admin Api Knox Version Structure
  property_count: 2
  slug: admin-api-knox-version-structure
- name: Admin Api Topology List Structure
  property_count: 1
  slug: admin-api-topology-list-structure
- name: Admin Api Topology Structure
  property_count: 3
  slug: admin-api-topology-structure
jsonld:
- class_count: 3
  name: Apache Knox Admin Api Descriptor Context
  property_count: 6
  slug: apache-knox-admin-api-descriptor-context
- class_count: 2
  name: Apache Knox Admin Api Knox Context
  property_count: 1
  slug: apache-knox-admin-api-knox-context
- class_count: 3
  name: Apache Knox Admin Api Topology Context
  property_count: 4
  slug: apache-knox-admin-api-topology-context
layout: provider
modified: '2026-05-19'
name: Apache Knox
nav: Providers
network: true
overview: 'Apache Knox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Descriptors API, Providers API, Topologies API, and 1 more. Tagged areas include API Gateway, Authentication, Hadoop, Open Source, and Security.


  The Apache Knox catalog on APIs.io includes 3 JSON-LD contexts and 2 Spectral governance rulesets.


  Apache Knox''s developer surface includes authentication, documentation, getting-started guide, and 18 more developer resources.'
plans:
- name: Apache Knox Plans Pricing
  plan_count: 3
  slug: apache-knox-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Apache Knox Rate Limits
  slug: apache-knox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache Knox — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-knox-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Apache Knox API Rules
  rule_count: 16
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 6
  slug: apache-knox-spectral-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    - against: base
      contribution: 1.31
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.66
  coverage:
    artifact_dirs: 21
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 52.6
    developer_ergonomics: 33.7
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 50.0
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-knox/apache-knox-2026-06-20T172116.png
security:
- kind: authentication
  name: Apache Knox Authentication
  slug: apache-knox-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Apache Knox Domain Security
  slug: apache-knox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Knox Vulnerability Disclosure
  slug: apache-knox-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-knox
tags:
- API Gateway
- Authentication
- Hadoop
- Open Source
- Security
- SSO
use_cases:
- description: Secure and centralize access to all Hadoop REST APIs through Knox.
  name: Hadoop Cluster Security
- description: Provide secure REST access to EMR, HDInsight, and Dataproc clusters.
  name: Cloud Hadoop Access
- description: Enable single sign-on across Ambari, Hue, Spark UI, and other Hadoop UIs.
  name: Hadoop SSO
- description: Proxy WebHDFS, Hive JDBC/REST, HBase REST, and YARN REST through Knox.
  name: REST API Proxying
website: https://www.apache.org/
---
