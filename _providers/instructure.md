---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Instructure Agentic Access
  operation_count: 23
  slug: instructure-agentic-access
  summary_line: 23 operations · 5 acting
api_count: 1
apis:
- description: The Canvas GraphQL API provides a flexible query interface for Canvas LMS data, allowing developers to request exactly the fields they need and reduce over-fetching. It follows the Relay Object Identi
  name: Canvas GraphQL API
  slug: canvas-graphql-api
- description: The Instructure Data Access Platform API provides bulk data query capabilities for Canvas data, enabling institutions and developers to access large datasets for analytics, reporting, and data warehou
  name: Data Access Platform (DAP) API
  slug: data-access-platform-api
- description: The Canvas Studio API provides programmatic access to Canvas Studio, Instructure's video and media platform, enabling account administrators and developers to manage media assets, captions, analytics,
  name: Canvas Studio API
  slug: canvas-studio-api
- baseURL: https://{canvas_domain}/api/v1
  baseurl_source: declared
  description: The ExternalTool API from Instructure — 1 operation(s) for externaltool.
  name: Instructure ExternalTool API
  slug: instructure-externaltool-api
- baseURL: https://{canvas_domain}/api/v1
  baseurl_source: declared
  description: The Lti::AccountExternalTool API from Instructure — 2 operation(s) for lti::accountexternaltool.
  name: Instructure Lti::AccountExternalTool API
  slug: instructure-lti-accountexternaltool-api
- baseURL: https://{canvas_domain}/api/v1
  baseurl_source: declared
  description: The Lti::AccountLookup API from Instructure — 1 operation(s) for lti::accountlookup.
  name: Instructure Lti::AccountLookup API
  slug: instructure-lti-accountlookup-api
- baseURL: https://{canvas_domain}/api/v1
  baseurl_source: declared
  description: The Lti::DataService API from Instructure — 2 operation(s) for lti::dataservice.
  name: Instructure Lti::DataService API
  slug: instructure-lti-dataservice-api
- baseURL: https://{canvas_domain}/api/v1
  baseurl_source: declared
  description: The Lti::IMS::Authentication API from Instructure — 1 operation(s) for lti::ims::authentication.
  name: Instructure Lti::IMS::Authentication API
  slug: instructure-lti-ims-authentication-api
- baseURL: https://{canvas_domain}/api/v1
  baseurl_source: declared
  description: The Lti::IMS::DynamicRegistration API from Instructure — 3 operation(s) for lti::ims::dynamicregistration.
  name: Instructure Lti::IMS::DynamicRegistration API
  slug: instructure-lti-ims-dynamicregistration-api
- baseURL: https://{canvas_domain}/api/v1
  baseurl_source: declared
  description: The Lti::IMS::LineItem API from Instructure — 2 operation(s) for lti::ims::lineitem.
  name: Instructure Lti::IMS::LineItem API
  slug: instructure-lti-ims-lineitem-api
- baseURL: https://{canvas_domain}/api/v1
  baseurl_source: declared
  description: The Lti::IMS::NamesAndRole API from Instructure — 2 operation(s) for lti::ims::namesandrole.
  name: Instructure Lti::IMS::NamesAndRole API
  slug: instructure-lti-ims-namesandrole-api
- baseURL: https://{canvas_domain}/api/v1
  baseurl_source: declared
  description: The Lti::IMS::Result API from Instructure — 2 operation(s) for lti::ims::result.
  name: Instructure Lti::IMS::Result API
  slug: instructure-lti-ims-result-api
- baseURL: https://{canvas_domain}/api/v1
  baseurl_source: declared
  description: The Lti::MembershipService API from Instructure — 1 operation(s) for lti::membershipservice.
  name: Instructure Lti::MembershipService API
  slug: instructure-lti-membershipservice-api
- baseURL: https://{canvas_domain}/api/v1
  baseurl_source: declared
  description: The Lti::ToolConfigurationsApi API from Instructure — 3 operation(s) for lti::toolconfigurationsapi.
  name: Instructure Lti::ToolConfigurationsApi API
  slug: instructure-lti-toolconfigurationsapi-api
- baseURL: https://{canvas_domain}/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Security API from Instructure — 2 operation(s) for security.
  name: Instructure Security API
  slug: instructure-security-api
artifact_total: 60
collections:
- collection_type: open
  name: Canvas LMS LTI ExternalTool API
  slug: open-instructure-externaltool-api
- collection_type: open
  name: Canvas LMS LTI ExternalTool Lti::AccountExternalTool API
  slug: open-instructure-lti-accountexternaltool-api
- collection_type: open
  name: Canvas LMS LTI ExternalTool Lti::AccountLookup API
  slug: open-instructure-lti-accountlookup-api
- collection_type: open
  name: Canvas LMS LTI ExternalTool Lti::DataService API
  slug: open-instructure-lti-dataservice-api
- collection_type: open
  name: Canvas LMS LTI ExternalTool Lti::IMS::Authentication API
  slug: open-instructure-lti-ims-authentication-api
- collection_type: open
  name: Canvas LMS LTI ExternalTool Lti::IMS::DynamicRegistration API
  slug: open-instructure-lti-ims-dynamicregistration-api
- collection_type: open
  name: Canvas LMS LTI ExternalTool Lti::IMS::LineItem API
  slug: open-instructure-lti-ims-lineitem-api
- collection_type: open
  name: Canvas LMS LTI ExternalTool Lti::IMS::NamesAndRole API
  slug: open-instructure-lti-ims-namesandrole-api
- collection_type: open
  name: Canvas LMS LTI ExternalTool Lti::IMS::Result API
  slug: open-instructure-lti-ims-result-api
- collection_type: open
  name: Canvas LMS LTI ExternalTool Lti::MembershipService API
  slug: open-instructure-lti-membershipservice-api
- collection_type: open
  name: Canvas LMS LTI ExternalTool Lti::ToolConfigurationsApi API
  slug: open-instructure-lti-toolconfigurationsapi-api
- collection_type: open
  name: Canvas LMS LTI ExternalTool Security API
  slug: open-instructure-security-api
common:
- group: other
  href: https://artifacts.apis.io/instructure/capabilities/instructure-capability-edges.yml
  title: Instructure Business Capability Map
  type: CapabilityMap
  url: capabilities/instructure-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/instructure/agentic-access/instructure-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/instructure-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/instructure/security/instructure-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/instructure-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/instructure/security/instructure-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/instructure-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/instructure/security/instructure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instructure-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/instructure/authentication/instructure-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instructure-authentication.yml
- group: auth
  href: https://artifacts.apis.io/instructure/scopes/instructure-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/instructure-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.instructure.com
- group: docs
  title: ''
  type: Documentation
  url: https://developerdocs.instructure.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/instructure
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/instructure
- group: company
  title: ''
  type: Blog
  url: https://www.instructure.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.instructure.com/canvas/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.instructure.com/
- group: other
  title: ''
  type: X
  url: https://x.com/instructure
- group: commercial
  href: https://artifacts.apis.io/instructure/plans/instructure-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instructure-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/instructure/rate-limits/instructure-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/instructure-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/instructure/finops/instructure-finops.yml
  title: ''
  type: FinOps
  url: finops/instructure-finops.yml
- group: design
  href: https://artifacts.apis.io/instructure/vocabulary/instructure-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/instructure-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/instructure/json-ld/instructure-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/instructure-context.jsonld
- group: other
  href: https://artifacts.apis.io/instructure/compliance/instructure-compliance.yml
  title: ''
  type: Attestations
  url: compliance/instructure-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/instructure/instructure.ai
created: '2026-06-13'
description: Instructure is an EdTech company best known for Canvas LMS, a widely adopted learning management system used by thousands of educational institutions and organizations worldwide. The platform provides a comprehensive REST API and GraphQL API enabling developers to programmatically access and manage courses, enrollments, assignments, grades, discussions, and institutional data. Instructure also offers the Data Access Platform (DAP) for bulk data queries, New Quizzes API, Canvas Studio API, and support for LTI 1.3 integrations. Authentication is handled via OAuth2 with per-token dynamic rate limiting, and all API responses are returned in JSON over HTTPS.
examples:
- key_count: 2
  name: Instructure Externaltool Examples
  slug: instructure-externaltool-examples
- key_count: 2
  name: Instructure Lti Accountexternaltool Examples
  slug: instructure-lti-accountexternaltool-examples
- key_count: 2
  name: Instructure Lti Accountlookup Examples
  slug: instructure-lti-accountlookup-examples
- key_count: 2
  name: Instructure Lti Dataservice Examples
  slug: instructure-lti-dataservice-examples
- key_count: 2
  name: Instructure Lti Ims Authentication Examples
  slug: instructure-lti-ims-authentication-examples
- key_count: 2
  name: Instructure Lti Ims Dynamicregistration Examples
  slug: instructure-lti-ims-dynamicregistration-examples
- key_count: 2
  name: Instructure Lti Ims Lineitem Examples
  slug: instructure-lti-ims-lineitem-examples
- key_count: 2
  name: Instructure Lti Ims Namesandrole Examples
  slug: instructure-lti-ims-namesandrole-examples
- key_count: 2
  name: Instructure Lti Ims Result Examples
  slug: instructure-lti-ims-result-examples
- key_count: 2
  name: Instructure Lti Membershipservice Examples
  slug: instructure-lti-membershipservice-examples
- key_count: 2
  name: Instructure Lti Toolconfigurationsapi Examples
  slug: instructure-lti-toolconfigurationsapi-examples
- key_count: 2
  name: Instructure Security Examples
  slug: instructure-security-examples
finops:
- has_sources: false
  method: generated
  name: Instructure Finops
  primary_unit: ''
  service_category: ''
  slug: instructure-finops
  template: true
graphqls:
- description: The Canvas LMS GraphQL API provides a flexible query interface for Canvas LMS data, allowing developers to request exactly the fields they need and reduce over-fetching. It follows the Relay Object Id
  name: Instructure Canvas GraphQL API
  slug: instructure-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/instructure.png
json_schemas:
- name: Lti Accountexternaltool Get Response
  property_count: 52
  slug: Lti-AccountExternalTool-GET-response
- name: Lti Accountlookup Get Response
  property_count: 7
  slug: Lti-AccountLookup-GET-response
- name: Lti Ims Dynamicregistration Get Response
  property_count: 3
  slug: Lti-IMS-DynamicRegistration-GET-response
- name: Lti Ims Dynamicregistration Post Response
  property_count: 11
  slug: Lti-IMS-DynamicRegistration-POST-response
- name: Lti Ims Lineitem Get Response
  property_count: 6
  slug: Lti-IMS-LineItem-GET-response
- name: Lti Ims Namesandrole Get Response
  property_count: 3
  slug: Lti-IMS-NamesAndRole-GET-response
- name: Lti Ims Result Get Response
  property_count: 5
  slug: Lti-IMS-Result-GET-response
- name: Lti Membershipservice Get Response
  property_count: 6
  slug: Lti-MembershipService-GET-response
- name: Security Get Response
  property_count: 14
  slug: Security-GET-response
jsonld:
- class_count: 63
  name: Instructure Context
  property_count: 22
  slug: instructure-context
layout: provider
modified: '2026-06-13'
name: Instructure
nav: Providers
network: true
overview: 'Instructure publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including ExternalTool API, Lti::AccountExternalTool API, Lti::AccountLookup API, and 12 more. Tagged areas include Enrollment, Instructure, EdTech, Education, and LMS.


  The Instructure catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Instructure''s developer surface includes authentication, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Instructure Plans Pricing
  plan_count: 3
  slug: instructure-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Instructure Rate Limits
  slug: instructure-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Instructure — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: instructure-jsonschema-spectral-rules
scopes:
- name: Instructure Scopes
  scope_count: 17
  slug: instructure-scopes
  summary_line: 17 scopes · authorizationCode
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 18.4
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.08
  coverage:
    artifact_dirs: 24
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 23.5
    contract_quality: 59.1
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 37.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/instructure/instructure-2026-06-20T183421.png
security:
- kind: authentication
  name: Instructure Authentication
  slug: instructure-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Instructure Domain Security
  slug: instructure-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Instructure Vulnerability Disclosure
  slug: instructure-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Instructure Trust Center
  slug: instructure-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
slug: instructure
tags:
- Enrollment
- Instructure
- EdTech
- Education
- LMS
- Canvas
- Courses
- Assignments
- Grades
- Discussions
- GraphQL
- LTI
website: https://www.instructure.com
---
