---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
api_count: 2
apis:
- baseURL: https://api.goledge.io
  baseurl_source: declared
  description: Data sources connected to Ledge (banks, payment service providers, ERPs, databases) and the datasets fetched from them.
  name: Ledge Sources API
  phrasing_intents:
  - id: getSources
    intent: List data sources and fetch issues
    question: Which data sources have failed to fetch or parse?
  phrasing_ops: 1
  slug: ledge-sources-api
- baseURL: https://api.goledge.io
  baseurl_source: declared
  description: Transactions, their matches, and their reconciliation status.
  name: Ledge Transactions API
  phrasing_intents:
  - id: queryTransactions
    intent: List transactions with match and reconciliation status
    question: Which transactions in my ledger are still unmatched?
  phrasing_ops: 1
  slug: ledge-transactions-api
artifact_total: 13
collections:
- collection_type: open
  name: Ledge Sources API
  slug: open-ledge-sources-api
- collection_type: open
  name: Ledge Sources Transactions API
  slug: open-ledge-transactions-api
common:
- group: commercial
  href: https://artifacts.apis.io/ledge/plans/ledge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ledge-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ledge/overview
- group: other
  href: https://artifacts.apis.io/ledge/overlays/ledge-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ledge-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.ledge.co
- group: start
  title: ''
  type: Portal
  url: https://app.goledge.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ledge.co
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ledge.co/api-reference/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ledge.co/api-reference/getting-started
- group: start
  title: ''
  type: Login
  url: https://app.goledge.io
- group: company
  title: ''
  type: Blog
  url: https://www.ledge.co/resources/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ledge.co/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.ledge.co/support-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ledge.co
- group: auth
  title: ''
  type: Security
  url: https://www.ledge.co/security
- group: auth
  href: https://artifacts.apis.io/ledge/security/ledge-trust-center.yml
  title: ''
  type: Compliance
  url: security/ledge-trust-center.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ledge.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ledge.co/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goledge
- group: build
  title: ''
  type: Integrations
  url: https://www.ledge.co/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ledge-finance
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.ledge.co/changelog
- group: operate
  href: https://artifacts.apis.io/ledge/changelog/ledge-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ledge-changelog.yml
- group: auth
  href: https://artifacts.apis.io/ledge/security/ledge-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ledge-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ledge/security/ledge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ledge-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ledge/scopes/ledge-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ledge-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ledge/authentication/ledge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ledge-authentication.yml
- group: design
  href: https://artifacts.apis.io/ledge/conventions/ledge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ledge-conventions.yml
- group: design
  href: https://artifacts.apis.io/ledge/conformance/ledge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ledge-conformance.yml
- group: design
  href: https://artifacts.apis.io/ledge/errors/ledge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ledge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ledge/lifecycle/ledge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ledge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ledge/data-model/ledge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ledge-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ledge/mcp/ledge-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ledge-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ledge/well-known/ledge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ledge-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ledge/llms/ledge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ledge-llms.txt
- group: agent
  href: https://artifacts.apis.io/ledge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/ledge/terms/ledge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ledge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ledge/privacy/ledge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ledge-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ledge/compliance/ledge-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ledge-compliance.yml
- group: other
  href: https://artifacts.apis.io/ledge/eligibility/ledge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ledge-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ledge/data-license/ledge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ledge-data-license.yml
created: '2026-07-17'
description: 'Ledge is an AI-powered close management, reconciliation and payment-operations platform for finance teams. It centralizes transaction and payment data from a company''s entire stack — banks, payment service providers, ERPs, billing systems, data warehouses and file feeds — and automates the work on top of it: multiway transaction matching, account and payment reconciliation, automated cash application, flux analysis, working papers, and journal entries posted back to the ERP with review and approval built in. Its Agent Studio lets teams build AI agents that execute close-checklist tasks, with human-in-the-loop review, rationale, and a queryable audit trail. Ledge exposes a REST API over its Sources and Transactions data, authorized with OAuth 2.0 client credentials. Founded in 2022, the company raised a $9M seed round led by NEA with participation from Vertex Ventures, FJ Labs and Picus Capital.'
finops:
- has_sources: true
  method: derived
  name: Ledge Finops
  primary_unit: ''
  service_category: ''
  slug: ledge-finops
  template: true
image: https://cdn.prod.website-files.com/63aadf1c20f6a6eb95024394/68df18eebbbc304be738307c_Ledge%20%7C%20put%20your%20close%20on%20ait-pilot%20with%20a%20team%20of%20AI%20agents.png
layout: provider
modified: '2026-07-19'
name: Ledge
nav: Providers
network: true
overview: 'Ledge is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Sources API and Transactions API. Tagged areas include Company, Fintech, Accounting, Reconciliation, and Financial Close.


  The Ledge catalog on APIs.io includes 1 Spectral governance ruleset.


  Ledge''s developer surface includes developer portal, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 33 more developer resources.'
plans:
- name: Ledge Plans Pricing
  plan_count: 3
  slug: ledge-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Ledge API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: ledge-rules
scopes:
- name: Ledge Scopes
  scope_count: 0
  slug: ledge-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.61
      facet: regulatory
      mean: 19.5
      score: 36.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.8
  coverage:
    artifact_dirs: 36
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 20.6
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 51.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ledge/ledge-2026-07-25T224813.png
security:
- kind: authentication
  name: Ledge Authentication
  slug: ledge-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Ledge Domain Security
  slug: ledge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ledge Trust Center
  slug: ledge-trust-center
  summary_line: SOC 1, SOC 2, ISO 42001, GDPR
skill_count: 2
skills:
- name: Audit Ledge source freshness and ingestion health
  slug: ledge-audit-source-freshness
  url: https://artifacts.apis.io/ledge/skills/ledge-audit-source-freshness.md
- name: Find and investigate unreconciled Ledge transactions
  slug: ledge-find-unreconciled-transactions
  url: https://artifacts.apis.io/ledge/skills/ledge-find-unreconciled-transactions.md
slug: ledge
tags:
- Company
- Fintech
- Accounting
- Reconciliation
- Financial Close
- Payment Operations
- Transaction Matching
- Cash Application
- Journal Entries
- AI Agents
- ERP Integration
- Finance Automation
website: https://www.ledge.co
---
