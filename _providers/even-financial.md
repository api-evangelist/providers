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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Even Financial Agentic Access
  operation_count: 22
  slug: even-financial-agentic-access
  summary_line: 22 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.engine.tech
  baseurl_source: declared
  description: '### Introduction Welcome to Engine by MoneyLion''s Integration Guide for our Supply Analytics data product, which provides funnel, payout and client tag data on specific leads and lead segments to bett'
  name: Even Financial Analytics API
  slug: even-financial-analytics-api
- baseURL: https://api.engine.tech
  baseurl_source: declared
  description: Approval probability reports contains data about the likelihood that a user with specified attributes will be approved for particular product offers. The user attributes are passed in the request's `P
  name: Even Financial Approval Probability API
  slug: even-financial-approval-probability-api
- baseURL: https://api.engine.tech
  baseurl_source: declared
  description: A lead combines information about a user with search criteria for financial products, and is submitted in exchange for a rate table. A rate table is a list of financial offers that match a submitted l
  name: Even Financial Lead API
  slug: even-financial-lead-api
- baseURL: https://api.engine.tech
  baseurl_source: declared
  description: 'Preview offers are matched based upon a simple set of anonymous criteria and as a result are not personalized. This is useful if you''d like to display offers without requesting personalized data. For '
  name: Even Financial Offer Preview API
  slug: even-financial-offer-preview-api
- baseURL: https://api.engine.tech
  baseurl_source: declared
  description: A collection of endpoints that can be used to improve a search experience.
  name: Even Financial UI Utils API
  slug: even-financial-ui-utils-api
- baseURL: https://api.engine.tech
  baseurl_source: declared
  description: The Pre Fill API from Even Financial — 2 operation(s) for pre fill.
  name: Even Financial Pre Fill API
  slug: even-financial-pre-fill-api
arazzos:
- description: Submit a consumer lead to Engine by MoneyLion and read back the resulting rate table of offers.
  name: Submit a lead and retrieve its rate table
  slug: even-financial-submit-lead-rate-table
artifact_total: 20
asyncapis:
- description: ''
  name: Even Financial Webhooks
  slug: even-financial-webhooks
collections:
- collection_type: open
  name: Engine by MoneyLion Analytics API
  slug: open-even-financial-analytics-api
- collection_type: open
  name: Engine by MoneyLion Analytics Approval Probability API
  slug: open-even-financial-approval-probability-api
- collection_type: open
  name: Engine by MoneyLion Analytics Lead API
  slug: open-even-financial-lead-api
- collection_type: open
  name: Engine by MoneyLion Analytics Prefill API
  slug: open-even-financial-prefill-api
- collection_type: open
  name: Engine by MoneyLion Analytics UI Utils API
  slug: open-even-financial-ui-utils-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.engine.tech/
- group: other
  href: https://artifacts.apis.io/even-financial/capabilities/even-financial-capability-edges.yml
  title: Even Financial Business Capability Map
  type: CapabilityMap
  url: capabilities/even-financial-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/even-financial/overlays/even-financial-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/even-financial-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://even-financial.gitbook.io/developer-center
- group: docs
  title: ''
  type: Documentation
  url: https://engine.tech/docs
- group: docs
  title: ''
  type: APIReference
  url: https://engine.tech/docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://even-financial.gitbook.io/developer-center/native-api-integrations/credit-cards-marketplace/getting-started
- group: company
  title: ''
  type: Blog
  url: https://engine.tech/blog
- group: operate
  title: ''
  type: Support
  url: https://engine.tech/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EVENFinancial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://engine.tech/about/legal#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://engine.tech/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.engine.tech
- group: auth
  href: https://artifacts.apis.io/even-financial/authentication/even-financial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/even-financial-authentication.yml
- group: auth
  href: https://artifacts.apis.io/even-financial/security/even-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/even-financial-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/even-financial/agentic-access/even-financial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/even-financial-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/even-financial/packages/even-financial-packages.yml
  title: ''
  type: Packages
  url: packages/even-financial-packages.yml
- group: build
  href: https://artifacts.apis.io/even-financial/packages/even-financial-packages.yml
  title: ''
  type: SDKs
  url: packages/even-financial-packages.yml
- group: agent
  href: https://artifacts.apis.io/even-financial/llms/even-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/even-financial-llms.txt
- group: agent
  href: https://artifacts.apis.io/even-financial/mcp/even-financial-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/even-financial-mcp.yml
- group: design
  href: https://artifacts.apis.io/even-financial/conventions/even-financial-conventions.yml
  title: ''
  type: Conventions
  url: conventions/even-financial-conventions.yml
- group: design
  href: https://artifacts.apis.io/even-financial/errors/even-financial-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/even-financial-problem-types.yml
- group: design
  href: https://artifacts.apis.io/even-financial/lifecycle/even-financial-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/even-financial-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/even-financial/changelog/even-financial-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/even-financial-changelog.yml
- group: design
  href: https://artifacts.apis.io/even-financial/components/even-financial-components.yml
  title: ''
  type: Components
  url: components/even-financial-components.yml
- group: design
  href: https://artifacts.apis.io/even-financial/data-model/even-financial-data-model.yml
  title: ''
  type: DataModel
  url: data-model/even-financial-data-model.yml
- group: design
  href: https://artifacts.apis.io/even-financial/conformance/even-financial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/even-financial-conformance.yml
- group: design
  href: https://artifacts.apis.io/even-financial/asyncapi/even-financial-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/even-financial-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/even-financial/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/even-financial/arazzo/even-financial-submit-lead-rate-table.yml
  title: Submit a lead and retrieve its rate table
  type: Arazzo
  url: arazzo/even-financial-submit-lead-rate-table.yml
- group: commercial
  href: https://artifacts.apis.io/even-financial/terms/even-financial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/even-financial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/even-financial/eligibility/even-financial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/even-financial-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/even-financial/ai-preferences/even-financial-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/even-financial-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/even-financial/data-license/even-financial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/even-financial-data-license.yml
created: '2026-07-17'
description: Engine by MoneyLion (formerly Even Financial) operates an embedded-finance search, comparison and recommendation engine for financial services. Its API matches consumers to personalized financial products — personal loans, credit cards, savings and deposit accounts, auto refinancing, HELOC and insurance — by submitting a lead (a user plus product search criteria) in exchange for a rate table of offers. The platform pairs the native API with embeddable marketplaces, calculators, widgets and mobile SDKs, plus approval-probability reports and channel-partner analytics. Even Financial was founded in 2015, backed by Canaan Partners, and rebranded to Engine by MoneyLion in 2023 following MoneyLion's acquisition.
image: https://cdn.prod.website-files.com/65c76d4633ca994639a589c7/65e2220541631373794b6e17_opengraph.png
layout: provider
modified: '2026-07-19'
name: Even Financial
nav: Providers
network: true
overview: 'Even Financial publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Approval Probability API, Lead API, and 3 more. Tagged areas include Company, Financial Services, Embedded Finance, Fintech, and Lending.


  The Even Financial catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Even Financial''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, changelog, and 27 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Even Financial API Rules
  rule_count: 67
  severity_counts:
    error: 54
    hint: 0
    info: 6
    warn: 7
  slug: even-financial-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 48.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.44
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 60.8
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/even-financial/even-financial-2026-07-25T213723.png
security:
- kind: authentication
  name: Even Financial Authentication
  slug: even-financial-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Even Financial Domain Security
  slug: even-financial-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: Get a loan approval probability report
  slug: even-financial-approval-probability
  url: https://artifacts.apis.io/even-financial/skills/even-financial-approval-probability.md
- name: Preview product offers
  slug: even-financial-preview-offers
  url: https://artifacts.apis.io/even-financial/skills/even-financial-preview-offers.md
- name: Submit a lead and get a rate table
  slug: even-financial-submit-lead-rate-table
  url: https://artifacts.apis.io/even-financial/skills/even-financial-submit-lead-rate-table.md
slug: even-financial
tags:
- Company
- Financial Services
- Embedded Finance
- Fintech
- Lending
- Personal Loans
- Credit Cards
- Marketplace
- Recommendation Engine
- Lead Generation
website: https://www.engine.tech/
---
