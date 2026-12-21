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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 82
  human_in_the_loop: 1
  name: Cyclr Agentic Access
  operation_count: 152
  slug: cyclr-agentic-access
  summary_line: 152 operations · 82 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Account Connector Custom Categories API from Cyclr, for account connector custom categories.
  name: Cyclr Account Connector Custom Categories API
  slug: cyclr-account-connector-custom-categories-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Account Connector Properties API from Cyclr, for account connector properties.
  name: Cyclr Account Connector Properties API
  slug: cyclr-account-connector-properties-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Account Connectors API from Cyclr, for account connectors.
  name: Cyclr Account Connectors API
  slug: cyclr-account-connectors-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Account Custom Connectors API from Cyclr, for account custom connectors.
  name: Cyclr Account Custom Connectors API
  slug: cyclr-account-custom-connectors-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Accounts API from Cyclr, for accounts.
  name: Cyclr Accounts API
  slug: cyclr-accounts-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Authentication API from Cyclr, for authentication.
  name: Cyclr Authentication API
  slug: cyclr-authentication-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Connectors API from Cyclr, for connectors.
  name: Cyclr Connectors API
  slug: cyclr-connectors-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Custom Fields API from Cyclr, for custom fields.
  name: Cyclr Custom Fields API
  slug: cyclr-custom-fields-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Cycles API from Cyclr, for cycles.
  name: Cyclr Cycles API
  slug: cyclr-cycles-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Edges API from Cyclr, for edges.
  name: Cyclr Edges API
  slug: cyclr-edges-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The MCP Servers API from Cyclr, for mcp servers.
  name: Cyclr MCP Servers API
  slug: cyclr-mcp-servers-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Methods API from Cyclr, for methods.
  name: Cyclr Methods API
  slug: cyclr-methods-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Steps API from Cyclr, for steps.
  name: Cyclr Steps API
  slug: cyclr-steps-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Templates API from Cyclr, for templates.
  name: Cyclr Templates API
  slug: cyclr-templates-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Transactions API from Cyclr, for transactions.
  name: Cyclr Transactions API
  slug: cyclr-transactions-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Users API from Cyclr, for users.
  name: Cyclr Users API
  slug: cyclr-users-api
artifact_total: 52
asyncapis:
- description: AsyncAPI specification for Cyclr webhook events. Cyclr is an embedded iPaaS/integration platform that emits webhook notifications when key events occur within accounts, cycles, connectors, and templat
  name: Cyclr Webhook Events
  slug: cyclr-cyclr-asyncapi
collections:
- collection_type: open
  name: Cyclr Accounts API
  slug: open-cyclr-accounts-api
- collection_type: open
  name: Cyclr Accounts Authentication API
  slug: open-cyclr-authentication-api
- collection_type: open
  name: Cyclr Accounts Connectors API
  slug: open-cyclr-connectors-api
- collection_type: open
  name: Cyclr Accounts Cycles API
  slug: open-cyclr-cycles-api
- collection_type: open
  name: Cyclr API
  slug: open-cyclr-cyclr
- collection_type: open
  name: Cyclr Accounts Data on Demand API
  slug: open-cyclr-data-on-demand-api
- collection_type: open
  name: Cyclr Accounts LAUNCH API
  slug: open-cyclr-launch-api
- collection_type: open
  name: Cyclr Accounts Marketplace API
  slug: open-cyclr-marketplace-api
- collection_type: open
  name: Cyclr Accounts Steps API
  slug: open-cyclr-steps-api
- collection_type: open
  name: Cyclr Accounts Templates API
  slug: open-cyclr-templates-api
common:
- group: other
  href: https://artifacts.apis.io/cyclr/capabilities/cyclr-capability-edges.yml
  title: Cyclr Business Capability Map
  type: CapabilityMap
  url: capabilities/cyclr-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/cyclr/rules/cyclr-rules.yml
  title: ''
  type: Spectral
  url: rules/cyclr-rules.yml
- group: design
  href: https://artifacts.apis.io/cyclr/rules/cyclr-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cyclr-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cyclr/rules/cyclr-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cyclr-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cyclr/rules/cyclr-api-rules.yml
  title: ''
  type: Spectral
  url: rules/cyclr-api-rules.yml
- group: agent
  href: https://artifacts.apis.io/cyclr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cyclr/data-model/cyclr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cyclr-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cyclr/changelog/cyclr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cyclr-changelog.yml
- group: design
  href: https://artifacts.apis.io/cyclr/conventions/cyclr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cyclr-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cyclr/scopes/cyclr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cyclr-scopes.yml
- group: operate
  href: https://artifacts.apis.io/cyclr/lifecycle/cyclr-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cyclr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cyclr/lifecycle/cyclr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cyclr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cyclr/errors/cyclr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cyclr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cyclr/conformance/cyclr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cyclr-conformance.yml
- group: other
  href: https://artifacts.apis.io/cyclr/overlays/cyclr-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cyclr-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cyclr/llms/cyclr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cyclr-llms.txt
- group: auth
  href: https://artifacts.apis.io/cyclr/well-known/cyclr-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cyclr-support-security.txt
- group: agent
  href: https://artifacts.apis.io/cyclr/well-known/cyclr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cyclr-well-known.yml
- group: other
  href: https://artifacts.apis.io/cyclr/hosts/cyclr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cyclr-hosts.yml
- group: build
  href: https://artifacts.apis.io/cyclr/integrations/cyclr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cyclr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cyclr/vendors/cyclr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cyclr-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://cyclr.com/blog/accelerating-saas-onboarding-with-seamless-integration
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cyclr/overview
- group: commercial
  href: https://artifacts.apis.io/cyclr/plans/cyclr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cyclr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cyclr/rate-limits/cyclr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cyclr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cyclr/finops/cyclr-finops.yml
  title: ''
  type: FinOps
  url: finops/cyclr-finops.yml
- group: agent
  href: https://artifacts.apis.io/cyclr/agentic-access/cyclr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cyclr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cyclr/security/cyclr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyclr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cyclr/authentication/cyclr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cyclr-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cyclr
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cyclr-systems-ltd
- group: company
  title: ''
  type: Website
  url: https://cyclr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://community.cyclr.com/user-documentation/api/introduction-to-the-cyclr-api
- group: docs
  title: ''
  type: APIReference
  url: https://cyclr.com/developers/api-reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cyclr.com/resources/developer
- group: operate
  title: ''
  type: Support
  url: https://support.portal.cyclr.com/servicedesk/customer/portals
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cyclr.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cyclr.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cyclr.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cyclr.com/terms-and-conditions
- group: build
  title: ''
  type: Integrations
  url: https://cyclr.com/connectors
- group: commercial
  title: ''
  type: Pricing
  url: https://cyclr.com/product/pricing
- group: other
  title: ''
  type: CaseStudies
  url: https://cyclr.com/case-studies
- group: learn
  title: ''
  type: Webinars
  url: https://cyclr.com/resources/webinars
- group: company
  title: ''
  type: Blog
  url: https://cyclr.com/blog
- group: other
  title: ''
  type: Branding
  url: https://cyclr.com/brand
- group: company
  title: ''
  type: Partners
  url: https://cyclr.com/become-a-partner
- group: auth
  title: ''
  type: Security
  url: https://cyclr.com/security-and-compliance
- group: auth
  title: ''
  type: GDPR
  url: https://cyclr.com/legal/gdpr-compliance
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://cyclr.com/sla
- group: operate
  title: ''
  type: ChangeLog
  url: https://community.cyclr.com/user-documentation/release-notes/introduction-to-release-notes
- group: start
  title: ''
  type: Login
  url: https://my.cyclr.com/account/login
- group: other
  title: ''
  type: GetStarted
  url: https://cyclr.com/get-started
- group: design
  href: https://artifacts.apis.io/cyclr/vocabulary/cyclr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cyclr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cyclr/rules/cyclr-api-rules.yml
  title: ''
  type: Rules
  url: rules/cyclr-api-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://cyclr.com/llms.txt
- group: other
  href: https://artifacts.apis.io/cyclr/compliance/cyclr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cyclr-compliance.yml
created: '2025-06-06'
description: Cyclr is an embedded iPaaS (integration platform as a service) used by SaaS vendors to deliver native integrations to their customers without each vendor building and maintaining one-off connectors. The platform provides a connector library covering hundreds of business applications (CRM, marketing, finance, support, ERP, e-commerce), drag-and-drop integration templates, embedded LAUNCH and Marketplace UIs, custom connector creation, fully managed authentication, and workflow orchestration. Cyclr exposes a public REST API at api.cyclr.com (with regional EU / AU / UK / US2 siblings) protected by OAuth 2.0 client credentials. Account-scoped calls require an X-Cyclr-Account header to identify the target Cyclr account.
finops:
- has_sources: true
  method: derived
  name: Cyclr Finops
  primary_unit: subscription
  service_category: ''
  slug: cyclr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cyclr.png
json_schemas:
- name: Cyclr Account
  property_count: 7
  slug: cyclr-account
- name: Cyclr Connector
  property_count: 7
  slug: cyclr-connector
- name: Cyclr Cycle
  property_count: 8
  slug: cyclr-cycle
- name: Cyclr Installed Connector
  property_count: 6
  slug: cyclr-installed-connector
- name: Cyclr Step
  property_count: 5
  slug: cyclr-step
- name: Cyclr Template
  property_count: 5
  slug: cyclr-template
jsonld:
- class_count: 0
  name: Cyclr Context
  property_count: 6
  slug: cyclr-context
layout: provider
modified: '2026-05-19'
name: Cyclr
nav: Providers
network: true
overview: 'Cyclr publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account Connector Custom Categories API, Account Connector Properties API, Account Connectors API, and 13 more. Tagged areas include Connectors, Custom Connectors, Data Synchronization, Embedded iPaaS, and Embedded SaaS Integration.


  The Cyclr catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Cyclr''s developer surface includes changelog, getting-started guide, authentication, documentation, API reference, support, pricing, and 50 more developer resources.'
plans:
- name: Cyclr Plans Pricing
  plan_count: 7
  slug: cyclr-plans-pricing
- name: Cyclr Price Estimates
  plan_count: 0
  slug: cyclr-price-estimates
random_paper: 21
rate_limits:
- limit_count: 4
  name: Cyclr Rate Limits
  slug: cyclr-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Cyclr — api rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 3
  slug: cyclr-api-rules
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Cyclr — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: cyclr-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cyclr — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cyclr-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Cyclr API Rules
  rule_count: 48
  severity_counts:
    error: 32
    hint: 0
    info: 4
    warn: 12
  slug: cyclr-rules
scopes:
- name: Cyclr Scopes
  scope_count: 4
  slug: cyclr-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: exemplar
  composite: 72.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.63
      facet: regulatory
      mean: 15.1
      score: 39.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 67.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.96
  coverage:
    artifact_dirs: 46
    catalog_earned: 81.0
    catalog_earned_first_party: 24.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 78.7
    contract_governance: 45.5
    contract_quality: 60.9
    developer_ergonomics: 58.7
    discoverability: 89.3
    operational_transparency: 83.3
  previous_composite: 71.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 5.9
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/cyclr/cyclr-2026-06-20T175412.png
security:
- kind: authentication
  name: Cyclr Authentication
  slug: cyclr-authentication
  summary_line: oauth2 · 3 schemes
- kind: domain-security
  name: Cyclr Domain Security
  slug: cyclr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: cyclr-authenticate
  slug: cyclr-authenticate
- name: cyclr-manage-account-connectors
  slug: cyclr-manage-account-connectors
- name: cyclr-manage-cycles
  slug: cyclr-manage-cycles
- name: cyclr-manage-mcp-server
  slug: cyclr-manage-mcp-server
- name: cyclr-monitor-transactions
  slug: cyclr-monitor-transactions
- name: cyclr-provision-account
  slug: cyclr-provision-account
slug: cyclr
tags:
- Connectors
- Custom Connectors
- Data Synchronization
- Embedded iPaaS
- Embedded SaaS Integration
- Embedded UI
- Integration Platform
- Integration
- Marketplace
- Authentication
- REST API
- Software-as-a-Service
- Templates
- Webhook
- White Label
- Workflows
website: https://cyclr.com/
---
