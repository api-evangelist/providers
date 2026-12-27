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
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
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
artifact_total: 63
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
- group: design
  href: https://artifacts.apis.io/instructure/rules/instructure-rules.yml
  title: ''
  type: Spectral
  url: rules/instructure-rules.yml
- group: design
  href: https://artifacts.apis.io/instructure/rules/instructure-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/instructure-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/instructure/json-ld/instructure-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/instructure-context.jsonld
- group: agent
  href: https://artifacts.apis.io/instructure/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.instructure.com/
- group: auth
  title: ''
  type: Security
  url: https://www.instructure.com/trust-center/vulnerability-disclosure
- group: design
  href: https://artifacts.apis.io/instructure/errors/instructure-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/instructure-problem-types.yml
- group: design
  href: https://artifacts.apis.io/instructure/conformance/instructure-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instructure-conformance.yml
- group: other
  href: https://artifacts.apis.io/instructure/overlays/instructure-security-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/instructure-security-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/instructure/llms/instructure-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instructure-llms.txt
- group: auth
  href: https://artifacts.apis.io/instructure/well-known/instructure-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/instructure-security.txt
- group: agent
  href: https://artifacts.apis.io/instructure/well-known/instructure-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instructure-well-known.yml
- group: other
  href: https://artifacts.apis.io/instructure/hosts/instructure-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/instructure-hosts.yml
- group: build
  href: https://artifacts.apis.io/instructure/integrations/instructure-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/instructure-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/instructure/vendors/instructure-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/instructure-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.instructure.com/es/soporte/terminos-sobre-soporte
- group: operate
  title: ''
  type: Support
  url: https://www.instructure.com/support/canvas-support-faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.instructure.com/privacy-security
- group: company
  title: ''
  type: Newsroom
  url: https://www.instructure.com/news
- group: start
  title: ''
  type: Login
  url: https://www.instructure.com/Login
- group: other
  title: ''
  type: Leadership
  url: https://www.instructure.com/about/leadership
- group: docs
  title: ''
  type: APIReference
  url: https://developerdocs.instructure.com/services/ab-connect/reference/providers
- group: other
  href: https://artifacts.apis.io/instructure/capabilities/instructure-capability-edges.yml
  title: Instructure Business Capability Map
  type: X-CapabilityMap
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
  type: Blog
  url: https://www.instructure.com/resources/blog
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
coverage:
  checked: '2026-12-21'
  detail: Developer documentation is public but no OpenAPI/GraphQL/AsyncAPI spec is accessible.
  evidence:
  - status: 403
    url: https://api-gateway.instructure.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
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


  The Instructure catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Instructure''s developer surface includes support, API reference, authentication, documentation, engineering blog, and 37 more developer resources.'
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
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Instructure API Rules
  rule_count: 63
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 5
  slug: instructure-rules
scopes:
- name: Instructure Scopes
  scope_count: 17
  slug: instructure-scopes
  summary_line: 17 scopes · authorizationCode
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.96
      facet: regulatory
      mean: 18.4
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.85
  coverage:
    artifact_dirs: 35
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.8
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 59.1
    developer_ergonomics: 36.6
    discoverability: 87.5
    operational_transparency: 28.6
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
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
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR, CSA STAR
skill_count: 2
skills:
- name: instructure-lti-dynamic-registration
  slug: instructure-lti-dynamic-registration
  url: https://artifacts.apis.io/instructure/skills/instructure-lti-dynamic-registration.md
- name: instructure-manage-lti-tool-configuration
  slug: instructure-manage-lti-tool-configuration
  url: https://artifacts.apis.io/instructure/skills/instructure-manage-lti-tool-configuration.md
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
