---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.1
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: SignNow Agentic Access
  operation_count: 22
  slug: signnow-agentic-access
  summary_line: 22 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.signnow.com
  baseurl_source: declared
  description: OAuth2 token management
  name: SignNow Authentication API
  slug: signnow-authentication-api
- baseURL: https://api.signnow.com
  baseurl_source: declared
  description: Upload, manage, and retrieve documents
  name: SignNow Documents API
  slug: signnow-documents-api
- baseURL: https://api.signnow.com
  baseurl_source: declared
  description: Document group envelope management
  name: SignNow Envelopes API
  slug: signnow-envelopes-api
- baseURL: https://api.signnow.com
  baseurl_source: declared
  description: Send signature invitations and manage signers
  name: SignNow Signing API
  slug: signnow-signing-api
- baseURL: https://api.signnow.com
  baseurl_source: declared
  description: Create and manage document templates
  name: SignNow Templates API
  slug: signnow-templates-api
- baseURL: https://api.signnow.com
  baseurl_source: declared
  description: User account management
  name: SignNow Users API
  slug: signnow-users-api
- baseURL: https://api.signnow.com
  baseurl_source: declared
  description: Event subscription and notification management
  name: SignNow Webhooks API
  slug: signnow-webhooks-api
artifact_total: 38
collections:
- collection_type: postman
  name: SignNow REST Authentication API
  slug: postman-signnow-authentication-api
- collection_type: postman
  name: SignNow REST Authentication Documents API
  slug: postman-signnow-documents-api
- collection_type: postman
  name: SignNow REST Authentication Envelopes API
  slug: postman-signnow-envelopes-api
- collection_type: postman
  name: SignNow REST Authentication Signing API
  slug: postman-signnow-signing-api
- collection_type: postman
  name: SignNow REST Authentication Templates API
  slug: postman-signnow-templates-api
- collection_type: postman
  name: SignNow REST Authentication Users API
  slug: postman-signnow-users-api
- collection_type: postman
  name: SignNow REST Authentication Webhooks API
  slug: postman-signnow-webhooks-api
- collection_type: open
  name: SignNow REST Authentication API
  slug: open-signnow-authentication-api
- collection_type: open
  name: SignNow REST Authentication Documents API
  slug: open-signnow-documents-api
- collection_type: open
  name: SignNow REST Authentication Envelopes API
  slug: open-signnow-envelopes-api
- collection_type: open
  name: SignNow REST Authentication Signing API
  slug: open-signnow-signing-api
- collection_type: open
  name: SignNow REST Authentication Templates API
  slug: open-signnow-templates-api
- collection_type: open
  name: SignNow REST Authentication Users API
  slug: open-signnow-users-api
- collection_type: open
  name: SignNow REST Authentication Webhooks API
  slug: open-signnow-webhooks-api
- collection_type: open
  name: SignNow REST API
  slug: open-signnow
common:
- group: commercial
  href: https://artifacts.apis.io/signnow/plans/signnow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signnow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/signnow/rate-limits/signnow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signnow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/signnow/finops/signnow-finops.yml
  title: ''
  type: FinOps
  url: finops/signnow-finops.yml
- group: other
  href: https://artifacts.apis.io/signnow/capabilities/signnow-capability-edges.yml
  title: SignNow Business Capability Map
  type: CapabilityMap
  url: capabilities/signnow-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.signnow.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/signnow/overview
- group: agent
  href: https://artifacts.apis.io/signnow/agentic-access/signnow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signnow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/signnow/security/signnow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signnow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/signnow/authentication/signnow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signnow-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/signnow-esignature
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/signnow
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.signnow.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.signnow.com
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://www.signnow.com/release-notes/signnow-api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.signnow.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.signnow.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.signnow.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.signnow.com/security
- group: build
  title: ''
  type: Integrations
  url: https://www.signnow.com/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.signnow.com/blog/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/signnow/sn-api-helper-mcp
- group: commercial
  href: https://artifacts.apis.io/signnow/terms/signnow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/signnow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/signnow/eligibility/signnow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/signnow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/signnow/ai-preferences/signnow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/signnow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/signnow/data-license/signnow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/signnow-data-license.yml
created: '2026-05-02'
description: SignNow is an e-signature platform by airSlate that enables businesses to send, sign, and manage legally binding documents electronically. It provides a REST API for embedding e-signature workflows, document creation, template management, and bulk signing operations into any application.
examples:
- key_count: 4
  name: SignNow Send Signature Invite Example
  slug: signnow-send-signature-invite-example
- key_count: 4
  name: SignNow Upload Document Example
  slug: signnow-upload-document-example
finops:
- has_sources: true
  method: derived
  name: SignNow Finops
  primary_unit: month / billed annually
  service_category: ''
  slug: signnow-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/signnow.png
json_schemas:
- name: SignNow Document
  property_count: 13
  slug: signnow-document
json_structures:
- name: SignNow Document Structure
  property_count: 0
  slug: signnow-document-structure
jsonld:
- class_count: 26
  name: Signnow Context
  property_count: 2
  slug: signnow-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp-server.signnow.com over HTTP.
  name: SignNow MCP Server
  slug: signnow
modified: '2026-05-19'
name: SignNow
nav: Providers
network: true
overview: 'SignNow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authentication API, Documents API, Envelopes API, and 4 more. Tagged areas include E-Signature, Document Management, and Workflow Automation.


  The SignNow catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SignNow''s developer surface includes authentication, documentation, release notes, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: SignNow Plans Pricing
  plan_count: 4
  slug: signnow-plans-pricing
- name: SignNow Price Estimates
  plan_count: 0
  slug: signnow-price-estimates
random_paper: 13
rate_limits:
- limit_count: 5
  name: SignNow Rate Limits
  slug: signnow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SignNow — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: signnow-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: SignNow API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 6
  slug: signnow-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.94
  coverage:
    artifact_dirs: 32
    catalog_earned: 62.5
    catalog_earned_first_party: 12.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 59.6
    contract_governance: 13.6
    contract_quality: 59.8
    developer_ergonomics: 44.2
    discoverability: 66.7
    operational_transparency: 35.7
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/signnow/signnow-2026-06-20T193914.png
security:
- kind: authentication
  name: SignNow Authentication
  slug: signnow-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SignNow Domain Security
  slug: signnow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: signnow
tags:
- E-Signature
- Document Management
- Workflow Automation
website: https://www.signnow.com/
---
