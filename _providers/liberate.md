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
  - sandbox
  - '{''url'': ''https://www.liberateinc.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.liberate.ai/ — a different registrable domain (liberateinc.com -> liberate.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HTTP interface for triggering Liberate workflows. A workflow is started with a PUT request carrying a bearer token, a flow slug, and a JSON context object. Every customer receives their own unique end
  name: Liberate Orchestration Platform API
  slug: orchestration
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/liberate/security/liberate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liberate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.liberateinc.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.liberateinc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.liberateinc.com/docs/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.liberateinc.com/docs/calling-a-workflow
- group: operate
  title: ''
  type: Support
  url: http://signup.liberateinc.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.liberateinc.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.liberateinc.com/request-demo
- group: start
  title: ''
  type: Login
  url: https://app.liberateinc.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.liberateinc.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liberateinc.com/legal/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/liberateinc.com/trust/a3f4px3jh3gd2prixhl6
- group: auth
  title: ''
  type: Compliance
  url: https://www.liberateinc.com/security
- group: build
  title: ''
  type: Integrations
  url: https://www.liberateinc.com/integrations
- group: other
  title: ''
  type: Glossary
  url: https://www.liberateinc.com/glossary
- group: other
  title: ''
  type: CaseStudies
  url: https://www.liberateinc.com/case-studies
- group: company
  title: ''
  type: News
  url: https://www.liberateinc.com/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/liberate-inc/
- group: operate
  href: https://artifacts.apis.io/liberate/changelog/liberate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/liberate-changelog.yml
- group: auth
  href: https://artifacts.apis.io/liberate/authentication/liberate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liberate-authentication.yml
- group: design
  href: https://artifacts.apis.io/liberate/conventions/liberate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/liberate-conventions.yml
- group: design
  href: https://artifacts.apis.io/liberate/conformance/liberate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liberate-conformance.yml
- group: design
  href: https://artifacts.apis.io/liberate/lifecycle/liberate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/liberate-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/liberate/sandbox/liberate-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/liberate-sandbox.yml
- group: design
  href: https://artifacts.apis.io/liberate/data-model/liberate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/liberate-data-model.yml
- group: agent
  href: https://artifacts.apis.io/liberate/llms/liberate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liberate-llms.txt
- group: auth
  href: https://artifacts.apis.io/liberate/security/liberate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/liberate-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/liberate/terms/liberate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liberate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liberate/privacy/liberate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liberate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liberate/compliance/liberate-compliance.yml
  title: ''
  type: Attestations
  url: compliance/liberate-compliance.yml
- group: other
  href: https://artifacts.apis.io/liberate/eligibility/liberate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liberate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/liberate/ai-preferences/liberate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/liberate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/liberate/data-license/liberate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/liberate-data-license.yml
created: '2026-07-17'
description: Liberate is an insurance-native AI company building generative voice, email, and SMS agents that resolve customer inquiries end-to-end for carriers, agencies, and brokers. Its "system of action" handles sales, servicing, and claims — verifying identity, gathering loss details, filing FNOL, and driving the downstream workflow — while integrating with core insurance systems such as Guidewire, Duck Creek, Vertafore, Applied, EZ Lynx, Salesforce, Insuresoft, TurboRater, Verisk, and CoreLogic. Underneath the AI agents sits the Liberate Orchestration Platform, a low-code workflow engine where developers compose modular workflows from connections, events, tasks, decision tables, and JSONata transformations, then version, release, and deploy them across QA and production environments. Workflows are triggered over HTTP with a bearer token against a per-customer integration endpoint. Liberate is backed by Redpoint Ventures and states SOC 2, HIPAA, PCI DSS, GDPR, and CCPA compliance.
image: https://cdn.prod.website-files.com/69d93976ca90059d5696cd0b/69d93976ca90059d5696cef7_Webclip.png
layout: provider
modified: '2026-07-19'
name: Liberate
nav: Providers
network: true
overview: 'Liberate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Insurance, Insurtech, and Voice AI.


  Liberate''s developer surface includes documentation, getting-started guide, support, engineering blog, signup flow, product news, changelog, and 26 more developer resources.'
random_paper: 0
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 16.6
      score: 20.6
      weight: 0.15
    base: 32.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.02
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 33.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liberate/liberate-2026-07-25T225016.png
security:
- kind: authentication
  name: Liberate Authentication
  slug: liberate-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Liberate Domain Security
  slug: liberate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Liberate Trust Center
  slug: liberate-trust-center
  summary_line: SOC 2, HIPAA, PCI DSS, GDPR, CCPA
slug: liberate
tags:
- Company
- Artificial Intelligence
- Insurance
- Insurtech
- Voice AI
- AI Agents
- Workflow Orchestration
- Claims Automation
- Low-Code
- Contact Center
website: https://www.liberateinc.com/
---
