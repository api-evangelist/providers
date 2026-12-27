---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Panaya's REST API surface, including the Test Dynamix APIs (Transaction, Cycles, Folder, Business Process, Test, Test Step, Step Run, Defect, Requirements — each supporting get-all/get/create/update),
  name: Panaya API
  slug: panaya-api
artifact_total: 6
asyncapis:
- description: ''
  name: Panaya Webhooks
  slug: panaya-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.panaya.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.panaya.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://success.panaya.com/docs/api
- group: docs
  title: ''
  type: Documentation
  url: https://success.panaya.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://success.panaya.com/docs/panaya-testing-api-supported-entities-and-functions
- group: start
  title: ''
  type: GettingStarted
  url: https://success.panaya.com/docs/api-guide
- group: auth
  href: https://artifacts.apis.io/panaya/authentication/panaya-authentication.yml
  title: ''
  type: Authentication
  url: authentication/panaya-authentication.yml
- group: design
  href: https://artifacts.apis.io/panaya/conventions/panaya-conventions.yml
  title: ''
  type: Conventions
  url: conventions/panaya-conventions.yml
- group: operate
  href: https://artifacts.apis.io/panaya/rate-limits/panaya-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/panaya-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/panaya/asyncapi/panaya-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/panaya-webhooks.yml
- group: design
  href: https://artifacts.apis.io/panaya/data-model/panaya-data-model.yml
  title: ''
  type: DataModel
  url: data-model/panaya-data-model.yml
- group: design
  href: https://artifacts.apis.io/panaya/lifecycle/panaya-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/panaya-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/panaya/changelog/panaya-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/panaya-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://success.panaya.com/docs/panaya-release-notes
- group: design
  href: https://artifacts.apis.io/panaya/conformance/panaya-conformance.yml
  title: ''
  type: Conformance
  url: conformance/panaya-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.panaya.com/gdpr-compliance/
- group: auth
  title: ''
  type: Security
  url: https://www.panaya.com/information-security-policy/
- group: auth
  href: https://artifacts.apis.io/panaya/security/panaya-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/panaya-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/panaya/security/panaya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panaya-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/panaya/llms/panaya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/panaya-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://success.panaya.com/docs
- group: operate
  title: ''
  type: HelpCenter
  url: https://success.panaya.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.panaya.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.panaya.com/panaya-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.panaya.com/panaya-privacy/
- group: start
  title: ''
  type: Login
  url: https://my.panaya.com/site/rdx
- group: commercial
  href: https://artifacts.apis.io/panaya/terms/panaya-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/panaya-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/panaya/privacy/panaya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/panaya-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/panaya/compliance/panaya-compliance.yml
  title: ''
  type: Attestations
  url: compliance/panaya-compliance.yml
- group: other
  href: https://artifacts.apis.io/panaya/eligibility/panaya-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/panaya-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/panaya/ai-preferences/panaya-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/panaya-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/panaya/data-license/panaya-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/panaya-data-license.yml
created: '2026-07-17'
description: Panaya is an enterprise change-intelligence and agentic-testing platform for business applications, helping organizations de-risk changes to SAP (including S/4HANA migrations and upgrades), Oracle (EBS, Cloud, NetSuite), Salesforce, Workday, ServiceNow and SuccessFactors. Its platform combines change impact analysis, test management and AI-driven test automation, with an agentic layer ("Seemore") that analyzes changes, generates and fixes tests, and guides teams. Panaya exposes a REST API (the Test Dynamix APIs plus code/patch upload and mass-export endpoints) with token-based authentication, documented rate limits, outbound webhooks via its Automation Rules Center, and integrations with Jira, SAP ChaRM and SAP Cloud ALM. Panaya is owned by Infosys and was previously backed by Battery Ventures.
image: https://www.panaya.com/wp-content/uploads/2021/01/panaya-logo.png
layout: provider
modified: '2026-10-06'
name: Panaya
nav: Providers
network: true
overview: 'Panaya is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Testing, Test Automation, Test Management, and Change Management.


  The Panaya catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Panaya''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 25 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 7
  name: Panaya Rate Limits
  slug: panaya-rate-limits
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 48.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.19
  coverage:
    artifact_dirs: 24
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 59.5
  previous_composite: 52.2
  provenance:
    conformance: first-party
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
screenshot: https://apis.io/screenshots/panaya/panaya-2026-08-07T191329.png
security:
- kind: authentication
  name: Panaya Authentication
  slug: panaya-authentication
  summary_line: apiKey/custom-token · 2 schemes
- kind: domain-security
  name: Panaya Domain Security
  slug: panaya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Panaya Vulnerability Disclosure
  slug: panaya-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: panaya
tags:
- Company
- Testing
- Test Automation
- Test Management
- Change Management
- Change Impact Analysis
- ERP
- SAP
- Oracle
- Salesforce
- Quality Assurance
- DevOps
website: https://www.panaya.com
---
