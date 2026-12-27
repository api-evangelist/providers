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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API to embed IRS-authorized income-tax preparation and e-filing. Create a Column Tax user, obtain a short-lived authenticated URL to launch the embedded filing UI, list a user's tax returns and j
  name: Column Tax API
  slug: column-tax-api
artifact_total: 4
asyncapis:
- description: ''
  name: Column Tax Webhooks
  slug: column-tax-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/column-tax/security/column-tax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/column-tax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.columntax.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.columntax.com/docs/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://docs.columntax.com/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.columntax.com/v1.1/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.columntax.com/docs/quick-start
- group: start
  title: ''
  type: Quickstart
  url: https://docs.columntax.com/docs/quick-start
- group: auth
  title: ''
  type: Authentication
  url: https://docs.columntax.com/reference/authentication
- group: operate
  title: ''
  type: Support
  url: https://www.columntax.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.columntax.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/column-tax
- group: operate
  title: ''
  type: StatusPage
  url: https://status.columntax.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.columntax.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.columntax.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/column-tax/packages/column-tax-packages.yml
  title: ''
  type: Packages
  url: packages/column-tax-packages.yml
- group: build
  href: https://artifacts.apis.io/column-tax/packages/column-tax-packages.yml
  title: ''
  type: SDKs
  url: packages/column-tax-packages.yml
- group: agent
  href: https://artifacts.apis.io/column-tax/llms/column-tax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/column-tax-llms.txt
- group: auth
  href: https://artifacts.apis.io/column-tax/authentication/column-tax-authentication.yml
  title: ''
  type: Authentication
  url: authentication/column-tax-authentication.yml
- group: design
  href: https://artifacts.apis.io/column-tax/conventions/column-tax-conventions.yml
  title: ''
  type: Conventions
  url: conventions/column-tax-conventions.yml
- group: design
  href: https://artifacts.apis.io/column-tax/errors/column-tax-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/column-tax-problem-types.yml
- group: design
  href: https://artifacts.apis.io/column-tax/lifecycle/column-tax-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/column-tax-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/column-tax/conformance/column-tax-conformance.yml
  title: ''
  type: Conformance
  url: conformance/column-tax-conformance.yml
- group: auth
  href: https://artifacts.apis.io/column-tax/conformance/column-tax-conformance.yml
  title: ''
  type: Compliance
  url: conformance/column-tax-conformance.yml
- group: agent
  href: https://artifacts.apis.io/column-tax/mcp/column-tax-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/column-tax-mcp.yml
- group: start
  href: https://artifacts.apis.io/column-tax/sandbox/column-tax-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/column-tax-sandbox.yml
- group: design
  href: https://artifacts.apis.io/column-tax/asyncapi/column-tax-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/column-tax-webhooks.yml
- group: design
  href: https://artifacts.apis.io/column-tax/data-model/column-tax-data-model.yml
  title: ''
  type: DataModel
  url: data-model/column-tax-data-model.yml
- group: design
  href: https://artifacts.apis.io/column-tax/components/column-tax-components.yml
  title: ''
  type: Components
  url: components/column-tax-components.yml
- group: commercial
  href: https://artifacts.apis.io/column-tax/terms/column-tax-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/column-tax-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/column-tax/privacy/column-tax-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/column-tax-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/column-tax/eligibility/column-tax-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/column-tax-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/column-tax/data-license/column-tax-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/column-tax-data-license.yml
created: '2026-07-17'
description: Column Tax is an IRS-authorized, API-first tax filing platform that lets banks, brokerages, neobanks, and SMB/freelancer fintech apps embed a full white-label income-tax preparation and e-file experience directly inside their own product. Partners create a Column Tax user via a server-side REST call, receive a short-lived authenticated URL, and launch the Column Tax UI (web loader or native iOS, Android, and React Native SDKs) embedded in their app, while webhooks report each user through the filing lifecycle. Column Tax offers DIY Filing and Expert Review products, is a SOC 2-certified and IRS-authorized e-file provider, and reports outcomes such as higher retention and direct-deposit switching for embedded partners.
image: https://cdn.prod.website-files.com/6262ffa3aeadc15ee876298b/627bf917c708fc0ec6460fcb_Text_Image.png
layout: provider
modified: '2026-07-18'
name: Column Tax
nav: Providers
network: true
overview: 'Column Tax is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Tax, Tax Filing, and Embedded Finance.


  The Column Tax catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Column Tax''s developer surface includes documentation, API reference, getting-started guide, quickstart, authentication, support, engineering blog, and 25 more developer resources.'
random_paper: 32
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 20.4
      score: 25.1
      weight: 0.15
    base: 43.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.25
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 69.8
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 44.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/column-tax/column-tax-2026-07-25T210102.png
security:
- kind: authentication
  name: Column Tax Authentication
  slug: column-tax-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Column Tax Domain Security
  slug: column-tax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: column-tax
tags:
- Company
- Fintech
- Tax
- Tax Filing
- Embedded Finance
- E-File
- Financial Services
- Banking
- API-First
website: https://www.columntax.com/
---
