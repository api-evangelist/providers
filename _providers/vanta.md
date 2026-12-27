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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Vanta Agentic Access
  operation_count: 37
  slug: vanta-agentic-access
  summary_line: 37 operations · 11 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.vanta.com
  baseurl_source: declared
  description: The Auditors API from Vanta — 1 operation(s) for auditors.
  name: Vanta Auditors API
  slug: vanta-auditors-api
- baseURL: https://api.vanta.com
  baseurl_source: declared
  description: The Audits API from Vanta — 15 operation(s) for audits.
  name: Vanta Audits API
  slug: vanta-audits-api
- baseURL: https://api.vanta.com
  baseurl_source: declared
  description: OAuth 2.0 token management
  name: Vanta Authentication API
  slug: vanta-authentication-api
- baseURL: https://api.vanta.com
  baseurl_source: declared
  description: Compliance controls and framework management
  name: Vanta Controls API
  slug: vanta-controls-api
- baseURL: https://api.vanta.com
  baseurl_source: declared
  description: Compliance evidence document management
  name: Vanta Documents API
  slug: vanta-documents-api
- baseURL: https://api.vanta.com
  baseurl_source: declared
  description: Integration configuration and status management
  name: Vanta Integrations API
  slug: vanta-integrations-api
- baseURL: https://api.vanta.com
  baseurl_source: declared
  description: Monitored resource management and scoping
  name: Vanta Resources API
  slug: vanta-resources-api
- baseURL: https://api.vanta.com
  baseurl_source: declared
  description: Automated test results and evidence
  name: Vanta Tests API
  slug: vanta-tests-api
- baseURL: https://api.vanta.com
  baseurl_source: declared
  description: User and personnel management
  name: Vanta Users API
  slug: vanta-users-api
- baseURL: https://api.vanta.com
  baseurl_source: declared
  description: Third-party vendor security review management
  name: Vanta Vendors API
  slug: vanta-vendors-api
- baseURL: https://api.vanta.com
  baseurl_source: declared
  description: Vulnerability tracking and remediation management
  name: Vanta Vulnerabilities API
  slug: vanta-vulnerabilities-api
artifact_total: 87
collections:
- collection_type: postman
  name: Conduct an audit Auditors API
  slug: postman-vanta-auditors-api
- collection_type: postman
  name: Conduct an audit Auditors Audits API
  slug: postman-vanta-audits-api
- collection_type: postman
  name: Conduct an audit Auditors Authentication API
  slug: postman-vanta-authentication-api
- collection_type: postman
  name: Conduct an audit Auditors Controls API
  slug: postman-vanta-controls-api
- collection_type: postman
  name: Conduct an audit Auditors Documents API
  slug: postman-vanta-documents-api
- collection_type: postman
  name: Conduct an audit Auditors Integrations API
  slug: postman-vanta-integrations-api
- collection_type: postman
  name: Conduct an audit Auditors Resources API
  slug: postman-vanta-resources-api
- collection_type: postman
  name: Conduct an audit Auditors Tests API
  slug: postman-vanta-tests-api
- collection_type: postman
  name: Conduct an audit Auditors Users API
  slug: postman-vanta-users-api
- collection_type: postman
  name: Conduct an audit Auditors Vendors API
  slug: postman-vanta-vendors-api
- collection_type: postman
  name: Conduct an audit Auditors Vulnerabilities API
  slug: postman-vanta-vulnerabilities-api
- collection_type: open
  name: Conduct an audit
  slug: open-vanta-auditor
- collection_type: open
  name: Conduct an audit Auditors API
  slug: open-vanta-auditors-api
- collection_type: open
  name: Conduct an audit Auditors Audits API
  slug: open-vanta-audits-api
- collection_type: open
  name: Conduct an audit Auditors Authentication API
  slug: open-vanta-authentication-api
- collection_type: open
  name: Conduct an audit Auditors Controls API
  slug: open-vanta-controls-api
- collection_type: open
  name: Conduct an audit Auditors Documents API
  slug: open-vanta-documents-api
- collection_type: open
  name: Conduct an audit Auditors Integrations API
  slug: open-vanta-integrations-api
- collection_type: open
  name: Conduct an audit Auditors Resources API
  slug: open-vanta-resources-api
- collection_type: open
  name: Conduct an audit Auditors Tests API
  slug: open-vanta-tests-api
- collection_type: open
  name: Conduct an audit Auditors Users API
  slug: open-vanta-users-api
- collection_type: open
  name: Conduct an audit Auditors Vendors API
  slug: open-vanta-vendors-api
- collection_type: open
  name: Conduct an audit Auditors Vulnerabilities API
  slug: open-vanta-vulnerabilities-api
- collection_type: open
  name: Vanta API
  slug: open-vanta
common:
- group: design
  href: https://artifacts.apis.io/vanta/rules/vanta-rules.yml
  title: ''
  type: Spectral
  url: rules/vanta-rules.yml
- group: design
  href: https://artifacts.apis.io/vanta/rules/vanta-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/vanta-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/vanta/json-ld/vanta-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vanta-context.jsonld
- group: design
  href: https://artifacts.apis.io/vanta/vocabulary/vanta-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vanta-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vanta/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vanta/data-model/vanta-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vanta-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vanta/changelog/vanta-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vanta-changelog.yml
- group: design
  href: https://artifacts.apis.io/vanta/conventions/vanta-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vanta-conventions.yml
- group: auth
  href: https://www.vanta.com/lp/demo-1k
  title: ''
  type: Compliance
  url: https://www.vanta.com/lp/demo-1k?utm_campaign=1k_offer&utm_source=founder-podcast&utm_medium=podcast
- group: auth
  title: ''
  type: Security
  url: https://www.vanta.com/disclosure
- group: design
  href: https://artifacts.apis.io/vanta/errors/vanta-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vanta-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vanta/conformance/vanta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vanta-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vanta/llms/vanta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vanta-llms.txt
- group: other
  href: https://artifacts.apis.io/vanta/a2a/vanta-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vanta-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vanta/mcp/vanta-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vanta-mcp.yml
- group: auth
  href: https://artifacts.apis.io/vanta/well-known/vanta-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vanta-security.txt
- group: auth
  href: https://artifacts.apis.io/vanta/well-known/vanta-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vanta-help-security.txt
- group: auth
  href: https://artifacts.apis.io/vanta/well-known/vanta-community-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vanta-community-security.txt
- group: agent
  href: https://artifacts.apis.io/vanta/well-known/vanta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vanta-well-known.yml
- group: other
  href: https://artifacts.apis.io/vanta/hosts/vanta-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vanta-hosts.yml
- group: build
  href: https://artifacts.apis.io/vanta/integrations/vanta-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vanta-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vanta/vendors/vanta-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vanta-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vanta/security/vanta-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vanta-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/vanta/plans/vanta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vanta-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vanta/rate-limits/vanta-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vanta-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vanta/finops/vanta-finops.yml
  title: ''
  type: FinOps
  url: finops/vanta-finops.yml
- group: other
  href: https://artifacts.apis.io/vanta/capabilities/vanta-capability-edges.yml
  title: Vanta Business Capability Map
  type: X-CapabilityMap
  url: capabilities/vanta-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.vanta.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/vanta/overview
- group: agent
  href: https://artifacts.apis.io/vanta/agentic-access/vanta-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vanta-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vanta/security/vanta-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vanta-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vanta/security/vanta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vanta-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vanta/authentication/vanta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vanta-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vanta/scopes/vanta-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vanta-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vanta-security
- group: start
  title: Developer Portal
  type: Portal
  url: https://developer.vanta.com/docs/vanta-api-overview
- group: auth
  title: Authentication Guide
  type: Authentication
  url: https://developer.vanta.com/docs/api-access-setup
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://developer.vanta.com/docs/vanta-first-api-request
- group: build
  title: Postman Collection
  type: PostmanCollection
  url: https://developer.vanta.com/docs/vanta-postman-setup
- group: operate
  title: FAQ
  type: FAQ
  url: https://developer.vanta.com/docs/faq
- group: docs
  title: Build Integrations
  type: Documentation
  url: https://developer.vanta.com/docs/build-integrations
- group: docs
  title: Manage Vendors
  type: Documentation
  url: https://developer.vanta.com/docs/manage-vendors
- group: company
  title: Connectors API Blog
  type: Blog
  url: https://www.vanta.com/resources/introducing-vantas-connectors-api
- group: other
  title: API Product Overview
  type: Product
  url: https://www.vanta.com/products/vanta-api
- group: build
  title: Auditor SDK TypeScript
  type: SDKs
  url: https://github.com/VantaInc/vanta-auditor-api-sdk-typescript
- group: build
  title: Auditor SDK Java
  type: SDKs
  url: https://github.com/VantaInc/vanta-auditor-api-sdk-java
- group: build
  title: MCP Server
  type: SDKs
  url: https://github.com/VantaInc/vanta-mcp-server
- group: build
  title: ESLint Plugin
  type: SDKs
  url: https://github.com/VantaInc/eslint-plugin-vanta
- group: docs
  title: Control Set
  type: Schema
  url: https://github.com/VantaInc/vanta-control-set
- group: build
  title: GitHub
  type: Integrations
  url: https://www.vanta.com/integrations/github
- group: operate
  title: April 2026 Updates
  type: ChangeLog
  url: https://www.vanta.com/resources/new-in-vanta-april-2026
- group: docs
  title: OpenAPI Spec
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/vanta/refs/heads/main/openapi/vanta-openapi.yml
- group: docs
  title: Auditor OpenAPI Spec
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/vanta/refs/heads/main/openapi/vanta-auditor-openapi.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.vanta.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vantainc/vanta-mcp-plugin
- group: company
  title: ''
  type: Website
  url: https://www.vanta.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.vanta.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.vanta.com/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.vanta.com/docs/quickstart/manage-vanta
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vanta.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vanta.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vanta.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vanta.com
- group: company
  title: ''
  type: Blog
  url: https://www.vanta.com/resources/introducing-vantas-connectors-api
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.vanta.com/whats-new
created: '2024-11-14'
description: Vanta is a trust management platform that automates security compliance for frameworks including SOC 2, ISO 27001, HIPAA, PCI DSS, and GDPR. The Vanta API enables organizations to programmatically manage their compliance posture, automate security monitoring, manage vulnerabilities, track controls, manage vendors, and integrate with existing tools and workflows.
examples:
- key_count: 2
  name: Vanta Create Vendor Example
  slug: vanta-create-vendor-example
- key_count: 2
  name: Vanta List Computers Example
  slug: vanta-list-computers-example
- key_count: 2
  name: Vanta List Controls Example
  slug: vanta-list-controls-example
- key_count: 2
  name: Vanta List Vulnerabilities Example
  slug: vanta-list-vulnerabilities-example
finops:
- has_sources: false
  method: generated
  name: Vanta Finops
  primary_unit: request
  service_category: API
  slug: vanta-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vanta.png
json_schemas:
- name: AccessToken
  property_count: 4
  slug: vanta-access-token
- name: AddAuditorInput
  property_count: 3
  slug: vanta-add-auditor-input
- name: ApiEndpointVulnerabilitySync
  property_count: 2
  slug: vanta-api-endpoint-vulnerability-sync
- name: Auditor
  property_count: 5
  slug: vanta-auditor
- name: Comment
  property_count: 7
  slug: vanta-comment
- name: ComputerListResponse
  property_count: 2
  slug: vanta-computer-list-response
- name: ConnectorListResponse
  property_count: 2
  slug: vanta-connector-list-response
- name: ControlListResponse
  property_count: 2
  slug: vanta-control-list-response
- name: Vanta Control
  property_count: 8
  slug: vanta-control
- name: CreateCustomControlInput
  property_count: 7
  slug: vanta-create-custom-control-input
- name: CreateCustomEvidenceRequestInput
  property_count: 7
  slug: vanta-create-custom-evidence-request-input
- name: CreateCustomResourceRequest
  property_count: 4
  slug: vanta-create-custom-resource-request
- name: CreateVendorRequest
  property_count: 4
  slug: vanta-create-vendor-request
- name: CustomEvidenceRequest
  property_count: 7
  slug: vanta-custom-evidence-request
- name: CustomResource
  property_count: 7
  slug: vanta-custom-resource
- name: DocumentListResponse
  property_count: 2
  slug: vanta-document-list-response
- name: Document
  property_count: 8
  slug: vanta-document
- name: Evidence
  property_count: 12
  slug: vanta-evidence
- name: FrameworkListResponse
  property_count: 2
  slug: vanta-framework-list-response
- name: IntegrationListResponse
  property_count: 2
  slug: vanta-integration-list-response
- name: PersonListResponse
  property_count: 2
  slug: vanta-person-list-response
- name: ResourceListResponse
  property_count: 2
  slug: vanta-resource-list-response
- name: SyncResponse
  property_count: 2
  slug: vanta-sync-response
- name: TestListResponse
  property_count: 2
  slug: vanta-test-list-response
- name: UpdateVendorRequest
  property_count: 4
  slug: vanta-update-vendor-request
- name: UserListResponse
  property_count: 2
  slug: vanta-user-list-response
- name: VendorListResponse
  property_count: 2
  slug: vanta-vendor-list-response
- name: Vanta Vendor
  property_count: 10
  slug: vanta-vendor
- name: VulnerabilityListResponse
  property_count: 2
  slug: vanta-vulnerability-list-response
- name: Vanta Vulnerability
  property_count: 11
  slug: vanta-vulnerability
json_structures:
- name: Vanta Vendor Structure
  property_count: 0
  slug: vanta-vendor-structure
- name: Vanta Vulnerability Structure
  property_count: 0
  slug: vanta-vulnerability-structure
jsonld:
- class_count: 15
  name: Vanta Context
  property_count: 27
  slug: vanta-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.vanta.com over HTTP.
  name: Vanta MCP Server
  slug: vanta
modified: '2026-05-19'
name: Vanta
nav: Providers
network: true
overview: 'Vanta publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Auditors API, Audits API, Authentication API, and 8 more. Tagged areas include Cybersecurity, Compliance, Security, Governance, and Risk Management.


  The Vanta catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Vanta''s developer surface includes changelog, authentication, developer portal, getting-started guide, FAQ, documentation, engineering blog, and 58 more developer resources.'
plans:
- name: Vanta Plans Pricing
  plan_count: 3
  slug: vanta-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Vanta Rate Limits
  slug: vanta-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vanta — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: vanta-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Vanta API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 7
  slug: vanta-rules
scopes:
- name: Vanta Scopes
  scope_count: 8
  slug: vanta-scopes
  summary_line: 8 scopes · clientCredentials
score:
  band: strong
  composite: 64.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.17
  coverage:
    artifact_dirs: 41
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 74.1
    developer_ergonomics: 73.8
    discoverability: 85.0
    operational_transparency: 45.2
  previous_composite: 64.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vanta/vanta-2026-06-20T200811.png
security:
- kind: authentication
  name: Vanta Authentication
  slug: vanta-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Vanta Domain Security
  slug: vanta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vanta Vulnerability Disclosure
  slug: vanta-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Vanta Trust Center
  slug: vanta-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 3
skills:
- name: vanta-audit-scope-fetch
  slug: vanta-audit-scope-fetch
  url: https://artifacts.apis.io/vanta/skills/vanta-audit-scope-fetch.md
- name: vanta-manage-vendors
  slug: vanta-manage-vendors
  url: https://artifacts.apis.io/vanta/skills/vanta-manage-vendors.md
- name: vanta-upload-and-list-documents
  slug: vanta-upload-and-list-documents
  url: https://artifacts.apis.io/vanta/skills/vanta-upload-and-list-documents.md
slug: vanta
tags:
- Cybersecurity
- Compliance
- Security
- Governance
- Risk Management
website: https://www.vanta.com/
---
