---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/auditoria/security/auditoria-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/auditoria-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/auditoria/security/auditoria-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auditoria-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.auditoria.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.auditoria.ai/hc/en-us
- group: operate
  title: ''
  type: Support
  url: https://www.auditoria.ai/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://blog.auditoria.ai/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.auditoria.ai/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/auditoria-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/auditoriaai/
- group: start
  title: ''
  type: Login
  url: https://app.auditoria.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.auditoria.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.auditoria.ai/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.auditoria.ai/trust/
- group: auth
  title: ''
  type: Security
  url: https://www.auditoria.ai/trust/
- group: auth
  href: https://artifacts.apis.io/auditoria/security/auditoria-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/auditoria-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.auditoria.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.auditoria.ai/hc/en-us/categories/360005816333-Auditoria-AI-Release-Notes
- group: operate
  href: https://artifacts.apis.io/auditoria/changelog/auditoria-changelog.yml
  title: Auditoria release notes (captured)
  type: ChangeLog
  url: changelog/auditoria-changelog.yml
- group: design
  href: https://artifacts.apis.io/auditoria/lifecycle/auditoria-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/auditoria-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/auditoria/well-known/auditoria-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/auditoria-well-known.yml
- group: auth
  href: https://artifacts.apis.io/auditoria/authentication/auditoria-authentication.yml
  title: ''
  type: Authentication
  url: authentication/auditoria-authentication.yml
- group: other
  href: https://artifacts.apis.io/auditoria/well-known/auditoria-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/auditoria-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/auditoria/scopes/auditoria-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/auditoria-scopes.yml
- group: agent
  href: https://artifacts.apis.io/auditoria/llms/auditoria-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auditoria-llms.txt
- group: design
  href: https://artifacts.apis.io/auditoria/conformance/auditoria-conformance.yml
  title: ''
  type: Conformance
  url: conformance/auditoria-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/auditoria/terms/auditoria-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/auditoria-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/auditoria/privacy/auditoria-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auditoria-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/auditoria/compliance/auditoria-compliance.yml
  title: ''
  type: Attestations
  url: compliance/auditoria-compliance.yml
- group: other
  href: https://artifacts.apis.io/auditoria/eligibility/auditoria-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/auditoria-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/auditoria/ai-preferences/auditoria-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/auditoria-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/auditoria/data-license/auditoria-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/auditoria-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: Auditoria is an API consumer, not an API provider - the only documented ways to move AP/AR data in or out are a prebuilt ERP connector (Workday, NetSuite, Oracle Fusion, Sage Intacct, Coupa) or the Universal Connector's CSV/JSON templates dropped on SFTP or an S3 bucket, and a help-center search for "webhook" across all 44 integration articles returns zero results.
  evidence:
  - status: 200
    url: https://docs.auditoria.ai/hc/en-us/articles/60112878955289-Auditoria-Universal-Connector
  - status: 404
    url: https://www.auditoria.ai/openapi.json
  - status: 200
    url: https://docs.auditoria.ai/api/v2/help_center/articles/search.json?query=webhook
  - status: 404
    url: https://auth.auditoria.ai/.well-known/oauth-protected-resource
  - status: 404
    url: https://www.auditoria.ai/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: Auditoria.AI is a San Jose, California software company, founded in 2019, that builds agentic AI "SmartBots" for the corporate finance back office. Its SmartVendor line (AP Helpdesk, AP Invoices, AP Accruals) and SmartCustomer line (AR Helpdesk, AR Collections, AR Remittances), together with SmartResearch and the Guardian data-protection layer, automate vendor onboarding and management, invoice capture and validation, accruals, collections, remittance application and audit readiness on top of a customer's existing ERP. The platform runs a finance-domain small language model over structured ERP records and unstructured invoices, remittances, emails and supplier documents, and executes work as configurable SmartFlow Skills / Agent Co-workers with human-in-the-loop review. Auditoria integrates into Workday, Oracle NetSuite, Oracle Fusion Cloud Financials, SAP, Sage Intacct, Coupa and ServiceNow, with a template-driven Universal Connector over SFTP or Amazon S3 for ERPs that have
  no native connector. Auditoria is an API consumer rather than an API provider - it publishes no public developer API, SDK, webhook surface or developer portal.
image: https://www.auditoria.ai/wp-content/uploads/www.auditoria.ai-featured-scaled.png
layout: provider
modified: '2026-08-06'
name: Auditoria.AI
nav: Providers
network: true
overview: 'Auditoria.AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Finance, Accounting, and Accounts Payable.


  Auditoria.AI''s developer surface includes documentation, support, engineering blog, changelog, authentication, and 26 more developer resources.'
random_paper: 2
scopes:
- name: Auditoria.AI Scopes
  scope_count: 14
  slug: auditoria-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials/deviceCode/implicit/refreshToken
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    base: 30.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.96
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 42.9
  previous_composite: 35.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auditoria/auditoria-2026-08-07T161929.png
security:
- kind: authentication
  name: Auditoria.AI Authentication
  slug: auditoria-authentication
  summary_line: openIdConnect/oauth2/saml2 · 3 schemes
- kind: domain-security
  name: Auditoria.AI Domain Security
  slug: auditoria-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Auditoria.AI Vulnerability Disclosure
  slug: auditoria-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Auditoria.AI Trust Center
  slug: auditoria-trust-center
  summary_line: SOC 2 Type II
slug: auditoria
tags:
- Company
- Artificial Intelligence
- Finance
- Accounting
- Accounts Payable
- Accounts Receivable
- Automation
- ERP
- Agents
- Software-as-a-Service
- Invoicing
- Procurement
website: https://www.auditoria.ai/
---
