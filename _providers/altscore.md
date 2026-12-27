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
  - security
  - sandbox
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
    cli: quarter
    consent_identity: signal
    delegated_identity: served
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Alternative-data aggregation for credit underwriting and scoring. Aggregates over 50 data sources into on-demand data requests that feed borrower enrichment and decisioning.
  name: AltData API
  slug: altdata-api
- description: Onboarding, KYC/KYB, identities, documents, deals, forms, workflows (v1 + v2), credit decisioning, evaluators, and policy rules. The default module of the AltScore SDK and CLI.
  name: Borrower Central API
  slug: borrower-central-api
- description: The loan lifecycle system — partners, clients, credit accounts, debts, disbursements, disbursement accounts, payment accounts, payment orders, and DPAs (payment agreements). Includes the webhooks surf
  name: Credit Management System API
  slug: credit-management-system-api
artifact_total: 12
asyncapis:
- description: ''
  name: Altscore Webhooks
  slug: altscore-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/altscore/plans/altscore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/altscore-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/altscore/security/altscore-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/altscore-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://altscore.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.altscore.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.altscore.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.altscore.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.altscore.ai/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AltScore
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.altscore.ai/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.altscore.ai/en/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.altscore.ai/en/#contacto
- group: auth
  title: ''
  type: Compliance
  url: https://www.altscore.ai/en/security
- group: build
  title: ''
  type: Postman
  url: https://docs.altscore.ai/
- group: build
  href: https://artifacts.apis.io/altscore/packages/altscore-packages.yml
  title: ''
  type: Packages
  url: packages/altscore-packages.yml
- group: build
  href: https://artifacts.apis.io/altscore/packages/altscore-packages.yml
  title: ''
  type: SDKs
  url: packages/altscore-packages.yml
- group: build
  href: https://artifacts.apis.io/altscore/cli/altscore-cli.yml
  title: ''
  type: CLI
  url: cli/altscore-cli.yml
- group: auth
  href: https://artifacts.apis.io/altscore/authentication/altscore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/altscore-authentication.yml
- group: auth
  href: https://artifacts.apis.io/altscore/scopes/altscore-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/altscore-scopes.yml
- group: other
  href: https://artifacts.apis.io/altscore/well-known/altscore-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/altscore-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/altscore/well-known/altscore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/altscore-well-known.yml
- group: agent
  href: https://artifacts.apis.io/altscore/mcp/altscore-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/altscore-mcp.yml
- group: agent
  href: https://artifacts.apis.io/altscore/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/altscore/llms/altscore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altscore-llms.txt
- group: design
  href: https://artifacts.apis.io/altscore/conventions/altscore-conventions.yml
  title: ''
  type: Conventions
  url: conventions/altscore-conventions.yml
- group: design
  href: https://artifacts.apis.io/altscore/conformance/altscore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/altscore-conformance.yml
- group: design
  href: https://artifacts.apis.io/altscore/lifecycle/altscore-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/altscore-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/altscore/sandbox/altscore-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/altscore-sandbox.yml
- group: design
  href: https://artifacts.apis.io/altscore/data-model/altscore-data-model.yml
  title: ''
  type: DataModel
  url: data-model/altscore-data-model.yml
- group: design
  href: https://artifacts.apis.io/altscore/asyncapi/altscore-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/altscore-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/altscore/security/altscore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altscore-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/altscore/terms/altscore-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/altscore-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/altscore/privacy/altscore-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/altscore-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/altscore/compliance/altscore-compliance.yml
  title: ''
  type: Attestations
  url: compliance/altscore-compliance.yml
- group: other
  href: https://artifacts.apis.io/altscore/eligibility/altscore-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/altscore-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/altscore/data-license/altscore-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/altscore-data-license.yml
created: '2026-07-17'
description: 'AltScore is a B2B credit infrastructure platform for Latin America — the "Rails of Lending" that lets any company build, embed, and deploy credit products in weeks instead of years. Its API surface spans three products: AltData, an aggregation layer over 50+ alternative and traditional data sources for underwriting and scoring; Borrower Central, an onboarding, KYC/KYB, identity, document, and workflow/decisioning engine; and a Credit Management System for the full loan lifecycle — disbursements, credit accounts, debts, payment orders, and DPAs. Access is through first-party Python and TypeScript SDKs, a Go CLI, and a Frontegg-backed OAuth/OIDC identity layer, with a dedicated sandbox environment and an in-production test mode (isTest) for UAT.'
finops:
- has_sources: true
  method: derived
  name: AltScore Finops
  primary_unit: query
  service_category: ''
  slug: altscore-finops
  template: false
image: https://altscore.ai/favicon.ico
layout: provider
modified: '2026-07-17'
name: AltScore
nav: Providers
network: true
overview: 'AltScore is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Credit, Lending, Fintech, and Credit Scoring.


  The AltScore catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  AltScore''s developer surface includes documentation, API reference, engineering blog, support, CLI, authentication, sandbox, and 28 more developer resources.'
plans:
- name: AltScore Plans Pricing
  plan_count: 3
  slug: altscore-plans-pricing
- name: AltScore Price Estimates
  plan_count: 0
  slug: altscore-price-estimates
random_paper: 21
scopes:
- name: AltScore Scopes
  scope_count: 3
  slug: altscore-scopes
  summary_line: 3 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.05
      facet: regulatory
      mean: 16.6
      score: 30.3
      weight: 0.15
    base: 52.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.96
  coverage:
    artifact_dirs: 30
    catalog_earned: 55.0
    catalog_earned_first_party: 12.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 79.1
    discoverability: 78.6
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 55.0
  provenance:
    conformance: first-party
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/altscore/altscore-2026-07-25T195844.png
security:
- kind: authentication
  name: AltScore Authentication
  slug: altscore-authentication
  summary_line: oauth2/apiKey/http · 5 schemes
- kind: domain-security
  name: AltScore Domain Security
  slug: altscore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AltScore Trust Center
  slug: altscore-trust-center
  summary_line: ISO 27001:2022, SOC 2
skill_count: 1
skills:
- name: altscore-api
  slug: altscore-api
  url: https://artifacts.apis.io/altscore/skills/altscore-api.md
slug: altscore
tags:
- Company
- Credit
- Lending
- Fintech
- Credit Scoring
- Underwriting
- KYC
- Financial Services
- Latin America
- Data Aggregation
- Workflows
- Decisioning
website: https://altscore.ai/
---
