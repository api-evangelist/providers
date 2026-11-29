---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: true
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 124
  human_in_the_loop: 0
  name: Cordial Agentic Access
  operation_count: 189
  slug: cordial-agentic-access
  summary_line: 189 operations · 124 acting
api_count: 2
apis:
- description: 'Cordial''s hosted Model Context Protocol server, which gives any MCP client secure read access to a Cordial account: audiences, messages, analytics, content, orchestrations, sculpt blocks and templates'
  name: Cordial MCP Server
  slug: cordial-mcp
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The account attributes API from Cordial — 4 operation(s) for account attributes.
  name: Cordial account attributes API
  slug: cordial-account-attributes-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The account lists API from Cordial — 7 operation(s) for account lists.
  name: Cordial account lists API
  slug: cordial-account-lists-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The account monitor export API from Cordial — 1 operation(s) for account monitor export.
  name: Cordial account monitor export API
  slug: cordial-account-monitor-export-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The alerts API from Cordial — 2 operation(s) for alerts.
  name: Cordial Alerts API
  slug: cordial-alerts-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The analytics audiences API from Cordial — 2 operation(s) for analytics audiences.
  name: Cordial analytics audiences API
  slug: cordial-analytics-audiences-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The analytics messages API from Cordial — 2 operation(s) for analytics messages.
  name: Cordial analytics messages API
  slug: cordial-analytics-messages-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The audiencecount API from Cordial — 1 operation(s) for audiencecount.
  name: Cordial Audiencecount API
  slug: cordial-audiencecount-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The automation templates API from Cordial — 15 operation(s) for automation templates.
  name: Cordial automation templates API
  slug: cordial-automation-templates-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The batch messages API from Cordial — 18 operation(s) for batch messages.
  name: Cordial batch messages API
  slug: cordial-batch-messages-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The contact activities API from Cordial — 2 operation(s) for contact activities.
  name: Cordial contact activities API
  slug: cordial-contact-activities-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The contact activity exports API from Cordial — 2 operation(s) for contact activity exports.
  name: Cordial contact activity exports API
  slug: cordial-contact-activity-exports-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The contact exports API from Cordial — 2 operation(s) for contact exports.
  name: Cordial contact exports API
  slug: cordial-contact-exports-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The contact imports API from Cordial — 2 operation(s) for contact imports.
  name: Cordial contact imports API
  slug: cordial-contact-imports-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The contacts API from Cordial — 17 operation(s) for contacts.
  name: Cordial Contacts API
  slug: cordial-contacts-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The data jobs API from Cordial — 5 operation(s) for data jobs.
  name: Cordial data jobs API
  slug: cordial-data-jobs-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The jobs API from Cordial — 4 operation(s) for jobs.
  name: Cordial Jobs API
  slug: cordial-jobs-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The message content includes API from Cordial — 4 operation(s) for message content includes.
  name: Cordial message content includes API
  slug: cordial-message-content-includes-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The orchestrations API from Cordial — 4 operation(s) for orchestrations.
  name: Cordial Orchestrations API
  slug: cordial-orchestrations-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The orders API from Cordial — 4 operation(s) for orders.
  name: Cordial Orders API
  slug: cordial-orders-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The ordersimport API from Cordial — 2 operation(s) for ordersimport.
  name: Cordial Ordersimport API
  slug: cordial-ordersimport-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The productimports API from Cordial — 2 operation(s) for productimports.
  name: Cordial Productimports API
  slug: cordial-productimports-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The products API from Cordial — 4 operation(s) for products.
  name: Cordial Products API
  slug: cordial-products-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The programs API from Cordial — 2 operation(s) for programs.
  name: Cordial Programs API
  slug: cordial-programs-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The supplements API from Cordial — 12 operation(s) for supplements.
  name: Cordial Supplements API
  slug: cordial-supplements-api
artifact_total: 77
asyncapis:
- description: ''
  name: Cordial Webhooks
  slug: cordial-webhooks
collections:
- collection_type: open
  name: Cordial account attributes API
  slug: open-cordial-account-attributes-api
- collection_type: open
  name: Cordial account lists API
  slug: open-cordial-account-lists-api
- collection_type: open
  name: Cordial account monitor export API
  slug: open-cordial-account-monitor-export-api
- collection_type: open
  name: Cordial Alerts API
  slug: open-cordial-alerts-api
- collection_type: open
  name: Cordial analytics audiences API
  slug: open-cordial-analytics-audiences-api
- collection_type: open
  name: Cordial analytics messages API
  slug: open-cordial-analytics-messages-api
- collection_type: open
  name: Cordial Audiencecount API
  slug: open-cordial-audiencecount-api
- collection_type: open
  name: Cordial automation templates API
  slug: open-cordial-automation-templates-api
- collection_type: open
  name: Cordial batch messages API
  slug: open-cordial-batch-messages-api
- collection_type: open
  name: Cordial contact activities API
  slug: open-cordial-contact-activities-api
- collection_type: open
  name: Cordial contact activity exports API
  slug: open-cordial-contact-activity-exports-api
- collection_type: open
  name: Cordial contact exports API
  slug: open-cordial-contact-exports-api
- collection_type: open
  name: Cordial contact imports API
  slug: open-cordial-contact-imports-api
- collection_type: open
  name: Cordial Contacts API
  slug: open-cordial-contacts-api
- collection_type: open
  name: Cordial data jobs API
  slug: open-cordial-data-jobs-api
- collection_type: open
  name: Cordial Jobs API
  slug: open-cordial-jobs-api
- collection_type: open
  name: Cordial message content includes API
  slug: open-cordial-message-content-includes-api
- collection_type: open
  name: Cordial Orchestrations API
  slug: open-cordial-orchestrations-api
- collection_type: open
  name: Cordial Orders API
  slug: open-cordial-orders-api
- collection_type: open
  name: Cordial Ordersimport API
  slug: open-cordial-ordersimport-api
- collection_type: open
  name: Cordial Productimports API
  slug: open-cordial-productimports-api
- collection_type: open
  name: Cordial Products API
  slug: open-cordial-products-api
- collection_type: open
  name: Cordial Programs API
  slug: open-cordial-programs-api
- collection_type: open
  name: Cordial Supplements API
  slug: open-cordial-supplements-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://cordial.com/feed/
- group: other
  href: https://artifacts.apis.io/cordial/capabilities/cordial-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/cordial-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cordial/agentic-access/cordial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cordial-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/cordial/overlays/cordial-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cordial-v1-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://cordial.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cordial.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.cordial.com/hc/en-us/categories/12092749097741-Developer-resources
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cordial.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://support.cordial.com/hc/en-us/articles/360001897772-Get-started-for-developers
- group: operate
  title: ''
  type: Support
  url: https://support.cordial.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.cordial.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://cordial.com/resource-library/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CordialExperience
- group: start
  title: ''
  type: SignUp
  url: https://cordial.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://admin.cordial.io/#login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cordial.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.cordial.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cordial.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.cordial.com/hc/en-us/sections/115000944092-Monthly-release-notes
- group: auth
  title: ''
  type: Compliance
  url: https://cordial.com/security/
- group: auth
  href: https://artifacts.apis.io/cordial/security/cordial-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cordial-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cordial/authentication/cordial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cordial-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cordial/scopes/cordial-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cordial-scopes.yml
- group: auth
  href: https://artifacts.apis.io/cordial/security/cordial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cordial-domain-security.yml
- group: build
  href: https://artifacts.apis.io/cordial/packages/cordial-packages.yml
  title: ''
  type: Packages
  url: packages/cordial-packages.yml
- group: build
  href: https://artifacts.apis.io/cordial/packages/cordial-packages.yml
  title: ''
  type: SDKs
  url: packages/cordial-packages.yml
- group: build
  href: https://artifacts.apis.io/cordial/cli/cordial-cli.yml
  title: ''
  type: CLI
  url: cli/cordial-cli.yml
- group: design
  href: https://artifacts.apis.io/cordial/components/cordial-components.yml
  title: ''
  type: Components
  url: components/cordial-components.yml
- group: agent
  href: https://artifacts.apis.io/cordial/well-known/cordial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cordial-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cordial/llms/cordial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cordial-llms.txt
- group: agent
  href: https://artifacts.apis.io/cordial/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cordial/conventions/cordial-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cordial-conventions.yml
- group: design
  href: https://artifacts.apis.io/cordial/errors/cordial-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cordial-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cordial/errors/cordial-error-keys.yml
  title: ''
  type: ErrorCodes
  url: errors/cordial-error-keys.yml
- group: design
  href: https://artifacts.apis.io/cordial/lifecycle/cordial-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cordial-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cordial/conformance/cordial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cordial-conformance.yml
- group: design
  href: https://artifacts.apis.io/cordial/data-model/cordial-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cordial-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cordial/changelog/cordial-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cordial-changelog.yml
- group: design
  href: https://artifacts.apis.io/cordial/asyncapi/cordial-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cordial-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/cordial/rate-limits/cordial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cordial-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/cordial/sandbox/cordial-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cordial-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/cordial/plans/cordial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cordial-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/cordial/terms/cordial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cordial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cordial/privacy/cordial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cordial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cordial/compliance/cordial-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cordial-compliance.yml
- group: other
  href: https://artifacts.apis.io/cordial/eligibility/cordial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cordial-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cordial/ai-preferences/cordial-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cordial-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cordial/data-license/cordial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cordial-data-license.yml
created: '2026-08-04'
description: 'Cordial is a cross-channel marketing and customer data platform headquartered in San Diego, California, used by consumer brands to unify customer data and orchestrate personalized messaging across email, SMS/MMS, RCS, mobile app (push, in-app, mobile inbox), website, and any external channel reachable over REST. The platform combines a native customer data platform built on a document database, real-time journey orchestration, identity resolution, and the Cordial Edge AI suite of brand-specific predictive models. Cordial is API-first: a documented Swagger 2.0 REST API at api.cordial.io exposes 106 operations across 24 resource groups covering contacts, contact activities, orders, products, supplements, lists, attributes, batch messages, automation templates, orchestrations, data jobs, imports/exports, alerts, and analytics. Alongside REST it publishes a hosted Model Context Protocol server with 56 read tools over 17 domains, a first-party npm CLI, mobile SDKs for iOS, Android,
  React Native and Expo, an embedded JavaScript listener, configurable outbound webhooks, and an open-source cookbook of packaged Claude Agent Skills.'
finops:
- has_sources: true
  method: derived
  name: Cordial Finops
  primary_unit: ''
  service_category: ''
  slug: cordial-finops
  template: true
image: https://kinlane-productions2.s3.amazonaws.com/api-evangelist-site/companies/cordial.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cordial.io over HTTP; 56 tools listed.
  name: Cordial MCP Server
  slug: cordial
modified: '2026-10-06'
name: Cordial
nav: Providers
network: true
overview: 'Cordial publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including account attributes API, account lists API, account monitor export API, and 22 more. Tagged areas include Company, Marketing, Marketing Automation, Messaging, and Email.


  The Cordial catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cordial''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 41 more developer resources.'
plans:
- name: Cordial Plans Pricing
  plan_count: 0
  slug: cordial-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Cordial Rate Limits
  slug: cordial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Cordial API Rules
  rule_count: 59
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 13
  slug: cordial-rules
scopes:
- name: Cordial Scopes
  scope_count: 2
  slug: cordial-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 20.4
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.87
  coverage:
    artifact_dirs: 44
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 56.6
    developer_ergonomics: 76.2
    discoverability: 75.0
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 60.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 32.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/cordial/cordial-2026-08-07T163810.png
security:
- kind: authentication
  name: Cordial Authentication
  slug: cordial-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Cordial Domain Security
  slug: cordial-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cordial Vulnerability Disclosure
  slug: cordial-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Cordial Trust Center
  slug: cordial-trust-center
  summary_line: SOC 2 Type II
skill_count: 16
skills:
- name: ai-model-profiler
  slug: cordial-ai-model-profiler
- name: audience-ai-breakdown
  slug: cordial-audience-ai-breakdown
- name: audience-count-snapshot
  slug: cordial-audience-count-snapshot
- name: audience-overlap-diff
  slug: cordial-audience-overlap-diff
- name: capability-adoption-audit
  slug: cordial-capability-adoption-audit
- name: contact-360-trace
  slug: cordial-contact-360-trace
- name: data-dependency-trace
  slug: cordial-data-dependency-trace
- name: experiment-report
  slug: cordial-experiment-report
- name: frequency-volume-revenue
  slug: cordial-frequency-volume-revenue
- name: list-growth-churn-trend
  slug: cordial-list-growth-churn-trend
- name: orchestration-performance-report
  slug: cordial-orchestration-performance-report
- name: personalization-discovery
  slug: cordial-personalization-discovery
- name: program-performance-report
  slug: cordial-program-performance-report
- name: send-health-diagnostic
  slug: cordial-send-health-diagnostic
- name: tag-coverage-audit
  slug: cordial-tag-coverage-audit
- name: where-used-lookup
  slug: cordial-where-used-lookup
slug: cordial
tags:
- Company
- Marketing
- Marketing Automation
- Messaging
- Email
- SMS
- Push Notifications
- Customer Data Platform
- Personalization
- Customer Engagement
- Artificial Intelligence
- Retail
- E-Commerce
website: https://cordial.com/
---
