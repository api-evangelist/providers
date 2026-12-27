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
- acting_count: 6
  human_in_the_loop: 0
  name: Apache Ranger Agentic Access
  operation_count: 13
  slug: apache-ranger-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://ranger.example.com/service
  baseurl_source: spec
  description: The Audit API from Apache Ranger — 1 operation(s) for audit.
  name: Apache Ranger Audit API
  slug: apache-ranger-audit-api
- baseURL: https://ranger.example.com/service
  baseurl_source: spec
  description: The Groups API from Apache Ranger — 1 operation(s) for groups.
  name: Apache Ranger Groups API
  slug: apache-ranger-groups-api
- baseURL: https://ranger.example.com/service
  baseurl_source: spec
  description: The Policies API from Apache Ranger — 2 operation(s) for policies.
  name: Apache Ranger Policies API
  slug: apache-ranger-policies-api
- baseURL: https://ranger.example.com/service
  baseurl_source: spec
  description: The Services API from Apache Ranger — 2 operation(s) for services.
  name: Apache Ranger Services API
  slug: apache-ranger-services-api
- baseURL: https://ranger.example.com/service
  baseurl_source: spec
  description: The Users API from Apache Ranger — 1 operation(s) for users.
  name: Apache Ranger Users API
  slug: apache-ranger-users-api
artifact_total: 75
collections:
- collection_type: open
  name: Apache Ranger REST Audit API
  slug: open-apache-ranger-audit-api
- collection_type: open
  name: Apache Ranger REST Audit Groups API
  slug: open-apache-ranger-groups-api
- collection_type: open
  name: Apache Ranger REST Audit Policies API
  slug: open-apache-ranger-policies-api
- collection_type: open
  name: Apache Ranger REST Audit Services API
  slug: open-apache-ranger-services-api
- collection_type: open
  name: Apache Ranger REST Audit Users API
  slug: open-apache-ranger-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/apache-ranger/plans/apache-ranger-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-ranger-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-ranger/rate-limits/apache-ranger-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-ranger-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-ranger/finops/apache-ranger-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-ranger-finops.yml
- group: other
  href: https://artifacts.apis.io/apache-ranger/capabilities/apache-ranger-capability-edges.yml
  title: Apache Ranger Business Capability Map
  type: CapabilityMap
  url: capabilities/apache-ranger-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://apache.org
- group: agent
  href: https://artifacts.apis.io/apache-ranger/agentic-access/apache-ranger-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-ranger-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-ranger/security/apache-ranger-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-ranger-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-ranger/security/apache-ranger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-ranger-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apache-ranger/authentication/apache-ranger-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apache-ranger-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/ranger
- group: docs
  title: ''
  type: Documentation
  url: https://ranger.apache.org/
- group: design
  href: https://artifacts.apis.io/apache-ranger/rules/apache-ranger-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-ranger-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-ranger/vocabulary/apache-ranger-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-ranger-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/apache-ranger/json-ld/apache-ranger-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-ranger-context.jsonld
created: '2026-03-16'
description: Apache Ranger is a framework to enable, monitor, and manage comprehensive data security across the Hadoop platform. It provides centralized security administration for fine-grained authorization policies across Hadoop ecosystem components.
examples:
- key_count: 2
  name: Apache Ranger Access Type Example
  slug: apache-ranger-access-type-example
- key_count: 12
  name: Apache Ranger Audit Entry Example
  slug: apache-ranger-audit-entry-example
- key_count: 2
  name: Apache Ranger Audit List Example
  slug: apache-ranger-audit-list-example
- key_count: 2
  name: Apache Ranger Group List Example
  slug: apache-ranger-group-list-example
- key_count: 9
  name: Apache Ranger Policy Example
  slug: apache-ranger-policy-example
- key_count: 4
  name: Apache Ranger Policy Item Example
  slug: apache-ranger-policy-item-example
- key_count: 4
  name: Apache Ranger Policy List Example
  slug: apache-ranger-policy-list-example
- key_count: 3
  name: Apache Ranger Policy Resource Example
  slug: apache-ranger-policy-resource-example
- key_count: 4
  name: Apache Ranger Ranger Group Example
  slug: apache-ranger-ranger-group-example
- key_count: 6
  name: Apache Ranger Ranger Service Example
  slug: apache-ranger-ranger-service-example
- key_count: 7
  name: Apache Ranger Ranger User Example
  slug: apache-ranger-ranger-user-example
- key_count: 2
  name: Apache Ranger Service List Example
  slug: apache-ranger-service-list-example
- key_count: 2
  name: Apache Ranger User List Example
  slug: apache-ranger-user-list-example
features:
- description: Manage security policies for all Hadoop services from a single interface
  name: Centralized Policy Management
- description: Column-level, row-level, and data masking policies for Hive and HBase
  name: Fine-Grained Access Control
- description: Context-aware policies based on user attributes and tag classifications
  name: Attribute-Based Access Control
- description: Comprehensive audit trail of all resource access events
  name: Audit Logging
- description: Supports HDFS, Hive, HBase, Kafka, Storm, Solr, Kudu, and more
  name: Multi-Service Support
- description: Sync users and groups from Active Directory or LDAP
  name: LDAP/AD Integration
- description: Delegate policy administration with security zones
  name: Security Zones
finops:
- has_sources: false
  method: generated
  name: Apache Ranger Finops
  primary_unit: request
  service_category: API
  slug: apache-ranger-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-ranger.png
integrations:
- description: Native HDFS and YARN authorization integration
  name: Apache Hadoop
- description: Column-level and row-level security for Hive queries
  name: Apache Hive
- description: Table and column family security for HBase
  name: Apache HBase
- description: Topic-level authorization for Kafka producers and consumers
  name: Apache Kafka
- description: Tag-based policies using Atlas data classifications
  name: Apache Atlas
json_schemas:
- name: AccessType
  property_count: 2
  slug: apache-ranger-access-type
- name: AuditEntry
  property_count: 12
  slug: apache-ranger-audit-entry
- name: AuditList
  property_count: 2
  slug: apache-ranger-audit-list
- name: GroupList
  property_count: 2
  slug: apache-ranger-group-list
- name: PolicyItem
  property_count: 4
  slug: apache-ranger-policy-item
- name: PolicyList
  property_count: 4
  slug: apache-ranger-policy-list
- name: PolicyResource
  property_count: 3
  slug: apache-ranger-policy-resource
- name: Policy
  property_count: 9
  slug: apache-ranger-policy
- name: RangerGroup
  property_count: 4
  slug: apache-ranger-ranger-group
- name: RangerService
  property_count: 6
  slug: apache-ranger-ranger-service
- name: RangerUser
  property_count: 7
  slug: apache-ranger-ranger-user
- name: ServiceList
  property_count: 2
  slug: apache-ranger-service-list
- name: UserList
  property_count: 2
  slug: apache-ranger-user-list
json_structures:
- name: Apache Ranger Access Type Structure
  property_count: 2
  slug: apache-ranger-access-type-structure
- name: Apache Ranger Audit Entry Structure
  property_count: 12
  slug: apache-ranger-audit-entry-structure
- name: Apache Ranger Audit List Structure
  property_count: 2
  slug: apache-ranger-audit-list-structure
- name: Apache Ranger Group List Structure
  property_count: 2
  slug: apache-ranger-group-list-structure
- name: Apache Ranger Policy Item Structure
  property_count: 4
  slug: apache-ranger-policy-item-structure
- name: Apache Ranger Policy List Structure
  property_count: 4
  slug: apache-ranger-policy-list-structure
- name: Apache Ranger Policy Resource Structure
  property_count: 3
  slug: apache-ranger-policy-resource-structure
- name: Apache Ranger Policy Structure
  property_count: 9
  slug: apache-ranger-policy-structure
- name: Apache Ranger Ranger Group Structure
  property_count: 4
  slug: apache-ranger-ranger-group-structure
- name: Apache Ranger Ranger Service Structure
  property_count: 6
  slug: apache-ranger-ranger-service-structure
- name: Apache Ranger Ranger User Structure
  property_count: 7
  slug: apache-ranger-ranger-user-structure
- name: Apache Ranger Service List Structure
  property_count: 2
  slug: apache-ranger-service-list-structure
- name: Apache Ranger User List Structure
  property_count: 2
  slug: apache-ranger-user-list-structure
jsonld:
- class_count: 13
  name: Apache Ranger Context
  property_count: 42
  slug: apache-ranger-context
layout: provider
modified: '2026-09-16'
name: Apache Ranger
nav: Providers
network: true
overview: 'Apache Ranger publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Audit API, Groups API, Policies API, and 2 more. Tagged areas include Access Control, Authorization, Hadoop, Policy Management, and Security.


  The Apache Ranger catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache Ranger''s developer surface includes authentication, documentation, and 12 more developer resources.'
plans:
- name: Apache Ranger Plans Pricing
  plan_count: 3
  slug: apache-ranger-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Apache Ranger Rate Limits
  slug: apache-ranger-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache Ranger — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-ranger-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Apache Ranger API Rules
  rule_count: 15
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 9
  slug: apache-ranger-spectral-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.34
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
    contract_quality: 60.9
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 33.3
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
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-ranger/apache-ranger-2026-06-20T172136.png
security:
- kind: authentication
  name: Apache Ranger Authentication
  slug: apache-ranger-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Apache Ranger Domain Security
  slug: apache-ranger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Ranger Vulnerability Disclosure
  slug: apache-ranger-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-ranger
tags:
- Access Control
- Authorization
- Hadoop
- Policy Management
- Security
- Apache
- Open Source
use_cases:
- description: Enforce column and row-level security on Hadoop data lake
  name: Data Lake Security
- description: Meet GDPR, HIPAA, and SOX requirements with audit logs and masking
  name: Regulatory Compliance
- description: Isolate access between teams and business units
  name: Multi-Tenant Authorization
- description: Control which applications can produce and consume Kafka topics
  name: Kafka Topic Authorization
website: https://apache.org
---
