---
access_model:
  confidence: high
  label: Published seat pricing, 15-user minimum, annual billing
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://www.sugarai.com/pricing
  - plans/sugarcrm-plans-pricing.yml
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Sugar REST API is hosted on each Sugar deployment at https://<site_url>/rest/v{version}/ (v10 through v11.27). SugarCloud instances are hosted on Sugar's own sugarondemand.com domain, so a cloud t
  name: Sugar REST API
  slug: sugar-rest-api
artifact_total: 10
asyncapis:
- description: ''
  name: Sugarcrm Webhooks
  slug: sugarcrm-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.sugarai.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.sugarai.com/documentation/sugar_developer/
- group: docs
  title: ''
  type: Documentation
  url: https://support.sugarai.com/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://support.sugarai.com/documentation/sugar_developer/sugar_developer_guide_26.1/integration/web_services/rest_api/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.sugarai.com/documentation/sugar_developer/sugar_developer_guide_26.1/
- group: operate
  title: ''
  type: Support
  url: https://sugarclub.sugarai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sugarai.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sugarcrm
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sugarai.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://portal.sugarondemand.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sugarai.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sugarai.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.sugarai.com/
- group: auth
  href: https://artifacts.apis.io/sugarcrm/authentication/sugarcrm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sugarcrm-authentication.yml
- group: design
  href: https://artifacts.apis.io/sugarcrm/conventions/sugarcrm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sugarcrm-conventions.yml
- group: design
  href: https://artifacts.apis.io/sugarcrm/errors/sugarcrm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sugarcrm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sugarcrm/lifecycle/sugarcrm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sugarcrm-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sugarcrm/lifecycle/sugarcrm-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sugarcrm-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sugarcrm/changelog/sugarcrm-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sugarcrm-changelog.yml
- group: design
  href: https://artifacts.apis.io/sugarcrm/conformance/sugarcrm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sugarcrm-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.sugarai.com/legal/security-trust
- group: auth
  href: https://artifacts.apis.io/sugarcrm/security/sugarcrm-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sugarcrm-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sugarcrm/security/sugarcrm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sugarcrm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sugarcrm/security/sugarcrm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sugarcrm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sugarcrm/security/sugarcrm-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sugarcrm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sugarcrm/well-known/sugarcrm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sugarcrm-security.txt
- group: build
  href: https://artifacts.apis.io/sugarcrm/packages/sugarcrm-packages.yml
  title: ''
  type: Packages
  url: packages/sugarcrm-packages.yml
- group: build
  href: https://artifacts.apis.io/sugarcrm/packages/sugarcrm-packages.yml
  title: ''
  type: SDKs
  url: packages/sugarcrm-packages.yml
- group: build
  href: https://artifacts.apis.io/sugarcrm/cli/sugarcrm-cli.yml
  title: ''
  type: CLI
  url: cli/sugarcrm-cli.yml
- group: commercial
  href: https://artifacts.apis.io/sugarcrm/plans/sugarcrm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sugarcrm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sugarcrm/rate-limits/sugarcrm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sugarcrm-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sugarcrm/asyncapi/sugarcrm-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sugarcrm-webhooks.yml
- group: start
  href: https://artifacts.apis.io/sugarcrm/sandbox/sugarcrm-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sugarcrm-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/sugarcrm/well-known/sugarcrm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sugarcrm-well-known.yml
- group: agent
  href: https://artifacts.apis.io/sugarcrm/llms/sugarcrm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sugarcrm-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sugarcrm/terms/sugarcrm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sugarcrm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sugarcrm/privacy/sugarcrm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sugarcrm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sugarcrm/compliance/sugarcrm-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sugarcrm-compliance.yml
- group: other
  href: https://artifacts.apis.io/sugarcrm/eligibility/sugarcrm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sugarcrm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sugarcrm/ai-preferences/sugarcrm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sugarcrm-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sugarcrm/data-license/sugarcrm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sugarcrm-data-license.yml
created: '2026-07-17'
description: SugarCRM — rebranded as SugarAI in April 2026, with www.sugarcrm.com now redirecting to www.sugarai.com — is a B2B sales CRM platform serving 4,000+ customers and over one million users across 120+ countries. Its product suite spans Sugar Sell (sales automation), Sugar Serve (customer service), Sugar Market (marketing automation), and sales-i (sales intelligence from ERP data), with an emphasis on domain-specific AI that surfaces opportunities and recommends next actions and native integration with 180+ ERP systems. Sugar exposes a REST API on every deployment at https://<site_url>/rest/v{version}/ (v10 through v11.27 as of the 26.1 Developer Guide), authenticated with two-legged OAuth 2.0 and returning JSON. The API covers CRM modules (Accounts, Contacts, Leads, Opportunities, Cases and more) with offset pagination, a /{module}/filter query surface, and role-based access control. Outbound events are delivered as Web Logic Hooks through the instance job queue. Official client
  libraries include the JavaScript Ventana connector and the PHP REST SDK. There is no public OpenAPI — the endpoint reference is served per instance at /rest/v{version}/help.
finops:
- has_sources: true
  method: derived
  name: SugarCRM Finops
  primary_unit: user
  service_category: ''
  slug: sugarcrm-finops
  template: false
image: https://www.sugarcrm.com/wp-content/uploads/2021/05/sugarcrm-facebook-card.png
layout: provider
modified: '2026-08-13'
name: SugarCRM
nav: Providers
network: true
overview: 'SugarCRM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, CRM, Sales, and Marketing.


  The SugarCRM catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  SugarCRM''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: SugarCRM Plans Pricing
  plan_count: 6
  slug: sugarcrm-plans-pricing
- name: SugarCRM Price Estimates
  plan_count: 0
  slug: sugarcrm-price-estimates
random_paper: 28
rate_limits:
- limit_count: 2
  name: SugarCRM Rate Limits
  slug: sugarcrm-rate-limits
score:
  band: exemplar
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 64.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.45
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 79.1
    discoverability: 73.2
    operational_transparency: 69.0
  previous_composite: 67.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sugarcrm/sugarcrm-2026-08-17T080426.png
security:
- kind: authentication
  name: SugarCRM Authentication
  slug: sugarcrm-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: SugarCRM Domain Security
  slug: sugarcrm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SugarCRM Vulnerability Disclosure
  slug: sugarcrm-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: SugarCRM Trust Center
  slug: sugarcrm-trust-center
  summary_line: ISO/IEC 27001, SOC 2 Type II, CSA STAR, EcoVadis
slug: sugarcrm
tags:
- Company
- Software-as-a-Service
- CRM
- Sales
- Marketing
- Customer Service
- Sales Automation
- REST API
- Webhook
- Sales Intelligence
website: https://www.sugarai.com/
---
