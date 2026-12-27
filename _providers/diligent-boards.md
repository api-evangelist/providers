---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: 'REST API for the Diligent One Platform (formerly HighBond) covering the governance, risk, and compliance surface - organizations, projects, control tests, risks, controls, issues, frameworks, results '
  name: Diligent HighBond API (Diligent One)
  slug: diligent-highbond-api
- description: GraphQL API for Diligent Entities - managing company/legal-entity records, their structure, obligations, and legal characteristics, plus an Entities Reports API. Root-level mutations create, update, a
  name: Diligent Entities API
  slug: diligent-entities-api
- description: Developer interface for the Diligent ESG platform, used to send activity-entry (usage) data into Diligent ESG from internal systems for sustainability and emissions reporting. REST over HTTPS with JSO
  name: Diligent ESG API
  slug: diligent-esg-api
- description: 'REST API built around standard HTTPS requests with JSON responses for the Diligent Workflow product. Reports across Business Areas, Job Owners, Jobs, Tasks, Campaigns, and expiries, plus creating and '
  name: Diligent Workflow API
  slug: diligent-workflow-api
- description: Diligent API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: Diligent API
  slug: diligent-boards-api
artifact_total: 17
common:
- group: design
  href: https://artifacts.apis.io/diligent-boards/rules/diligent-boards-rules.yml
  title: ''
  type: Spectral
  url: rules/diligent-boards-rules.yml
- group: design
  href: https://artifacts.apis.io/diligent-boards/json-ld/diligent-boards-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/diligent-boards-context.jsonld
- group: design
  href: https://artifacts.apis.io/diligent-boards/vocabulary/diligent-boards-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/diligent-boards-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/diligent-boards/data-model/diligent-boards-data-model.yml
  title: ''
  type: DataModel
  url: data-model/diligent-boards-data-model.yml
- group: operate
  href: https://artifacts.apis.io/diligent-boards/changelog/diligent-boards-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/diligent-boards-changelog.yml
- group: design
  href: https://artifacts.apis.io/diligent-boards/conventions/diligent-boards-conventions.yml
  title: ''
  type: Conventions
  url: conventions/diligent-boards-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.diligent.com/
- group: auth
  href: https://artifacts.apis.io/diligent-boards/security/diligent-boards-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/diligent-boards-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/diligent-boards/authentication/diligent-boards-authentication.yml
  title: ''
  type: Authentication
  url: authentication/diligent-boards-authentication.yml
- group: design
  href: https://artifacts.apis.io/diligent-boards/conformance/diligent-boards-conformance.yml
  title: ''
  type: Conformance
  url: conformance/diligent-boards-conformance.yml
- group: agent
  href: https://artifacts.apis.io/diligent-boards/well-known/diligent-boards-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/diligent-boards-well-known.yml
- group: other
  href: https://artifacts.apis.io/diligent-boards/hosts/diligent-boards-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/diligent-boards-hosts.yml
- group: build
  href: https://artifacts.apis.io/diligent-boards/integrations/diligent-boards-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/diligent-boards-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/diligent-boards/vendors/diligent-boards-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/diligent-boards-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.diligent.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.diligent.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.diligent.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.diligent.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.diligent.com/company/newsroom
- group: start
  title: ''
  type: Login
  url: https://www.diligent.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.diligent.com/resources/blog
- group: auth
  href: https://artifacts.apis.io/diligent-boards/security/diligent-boards-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/diligent-boards-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/diligent-boards/security/diligent-boards-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/diligent-boards-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/diligent-boards/security/diligent-boards-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diligent-boards-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/diligent
- group: company
  title: ''
  type: Website
  url: https://www.diligent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.diligent.com/
- group: company
  title: ''
  type: Partners
  url: https://www.diligent.com/company/partners
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.diligent.com/docs/api_terms_of_use
- group: other
  title: ''
  type: BoardManagement
  url: https://www.diligent.com/lp/more-than-a-board-portal
- group: commercial
  href: https://artifacts.apis.io/diligent-boards/terms/diligent-boards-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/diligent-boards-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/diligent-boards/eligibility/diligent-boards-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/diligent-boards-eligibility.yml
created: '2026-07-05'
description: Diligent Corporation is a governance, risk, and compliance (GRC) software company best known for its board management portal (Diligent Boards / Boardbooks) and the broader Diligent One Platform, which unifies board management, enterprise risk, audit, compliance, entity management, and ESG. The board portal itself is a security-hardened product with no public developer API - it is integrated through SSO (SAML 2.0), SCIM provisioning, and packaged connectors (Okta, Microsoft 365/Teams, Zoom, DocuSign). Diligent does, however, publish a real developer portal at developer.diligent.com covering the GRC side of the platform - the HighBond (Diligent One) REST API for audit/risk/compliance data, a GraphQL Entities API for legal-entity and subsidiary management, an ESG API for activity/usage data, and a Workflow API for jobs, tasks, and campaigns. API access is customer/partner-gated (a HighBond API key or SSO-scoped token is required) and pricing is quote-based via Diligent sales.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/diligent-boards.png
json_schemas:
- name: GetReportsCorporaterelationshipsMetaResponse
  property_count: 6
  slug: diligent-boards-get-reports-corporaterelationships-meta-response
- name: GetReportsPendingeventsMetaResponse
  property_count: 6
  slug: diligent-boards-get-reports-pendingevents-meta-response
- name: PostReportsAppointmentsRequest
  property_count: 5
  slug: diligent-boards-post-reports-appointments-request
- name: PostReportsCorporaterelationshipsRequest
  property_count: 5
  slug: diligent-boards-post-reports-corporaterelationships-request
- name: PostReportsPartnershipsRequest
  property_count: 5
  slug: diligent-boards-post-reports-partnerships-request
- name: PostReportsShareholdersRequest
  property_count: 5
  slug: diligent-boards-post-reports-shareholders-request
jsonld:
- class_count: 38
  name: Diligent Boards Context
  property_count: 23
  slug: diligent-boards-context
layout: provider
modified: '2026-10-06'
name: Diligent
nav: Providers
network: true
overview: 'Diligent is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Governance, Risk Management, Compliance, GRC, and Board Management.


  The Diligent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Diligent''s developer surface includes changelog, authentication, support, pricing, engineering blog, documentation, and 26 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Diligent API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 2
  slug: diligent-boards-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 37.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.67
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 22.3
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 38.1
  previous_composite: 18.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/diligent-boards/diligent-boards-2026-07-25T212042.png
security:
- kind: authentication
  name: Diligent Authentication
  slug: diligent-boards-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Diligent Domain Security
  slug: diligent-boards-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Diligent Vulnerability Disclosure
  slug: diligent-boards-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Diligent Trust Center
  slug: diligent-boards-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, GDPR
slug: diligent-boards
tags:
- Governance
- Risk Management
- Compliance
- GRC
- Board Management
- Audit
- Entity Management
- ESG
- Enterprise
website: https://www.diligent.com/
---
