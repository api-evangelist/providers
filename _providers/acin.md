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
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The GraphQL gateway that backs the Acin / CUBE Platform web application. It is served from Acin's own Azure API Management instance at apim-prod.acin.com and is referenced by name in the application b
  name: Acin Platform GraphQL Gateway
  slug: acin-platform-graphql-gateway
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/acin/security/acin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.acin.com/
- group: company
  title: ''
  type: About
  url: https://www.acin.com/company/about/
- group: docs
  title: ''
  type: Documentation
  url: https://acin-documentation-prd01.azureedge.net/docs/intro
- group: start
  title: ''
  type: Login
  url: https://app.acin.com/
- group: operate
  title: ''
  type: Support
  url: https://www.acin.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.acin.com/resources/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.acin.com/feed/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acin.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acin.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/acin-ltd
- group: auth
  href: https://artifacts.apis.io/acin/security/acin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/acin-trust-center.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.acin.com/release-note/acin-release-notes-and-product-updates-q2-2025/
- group: agent
  href: https://artifacts.apis.io/acin/well-known/acin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/acin-well-known.yml
- group: auth
  href: https://artifacts.apis.io/acin/authentication/acin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acin-authentication.yml
- group: auth
  href: https://artifacts.apis.io/acin/scopes/acin-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/acin-scopes.yml
- group: design
  href: https://artifacts.apis.io/acin/conformance/acin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acin-conformance.yml
- group: auth
  href: https://artifacts.apis.io/acin/security/acin-trust-center.yml
  title: ''
  type: Compliance
  url: security/acin-trust-center.yml
- group: design
  href: https://artifacts.apis.io/acin/data-model/acin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acin-data-model.yml
- group: design
  href: https://artifacts.apis.io/acin/conventions/acin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/acin-conventions.yml
- group: design
  href: https://artifacts.apis.io/acin/lifecycle/acin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/acin-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/acin/plans/acin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acin/rate-limits/acin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acin-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/acin/llms/acin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acin-llms.txt
- group: operate
  href: https://artifacts.apis.io/acin/changelog/acin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/acin-changelog.yml
created: '2026-09-06'
description: Acin is a London-based operational and non-financial risk (NFR) data company for financial services, founded in 2018 and acquired by regulatory-intelligence firm CUBE in June 2025. Its platform ingests a bank's process, risk and control inventories, standardises them against Acin's published Data Technical Standards — a documented model of Controls, Risks, Processes, Risk Inventories, Regulations, Regulators and Penalties — and benchmarks them anonymously across a peer network of tier-one banks, turning control assessment from a qualitative exercise into a quantified one. Acin is backed by Barclays, BNP Paribas, Citi, J.P. Morgan, Lloyds Banking Group, Fitch Ventures, Notion Capital and Talis Capital, and is listed on the Microsoft Azure Marketplace. It is delivered as a tenant-gated web platform at app.acin.com backed by an Azure API Management GraphQL gateway; there is no public developer program or machine-readable contract.
image: https://www.acin.com/wp-content/uploads/2024/02/icon-1x1-1-300x300.png
layout: provider
modified: '2026-09-06'
name: Acin
nav: Providers
network: true
overview: 'Acin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Operational Risk, Risk Management, Non-Financial Risk, and Financial Services.


  Acin''s developer surface includes documentation, support, engineering blog, changelog, authentication, and 20 more developer resources.'
plans:
- name: Acin Plans Pricing
  plan_count: 0
  slug: acin-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Acin Rate Limits
  slug: acin-rate-limits
scopes:
- name: Acin Scopes
  scope_count: 14
  slug: acin-scopes
  summary_line: 14 scopes
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 20.4
      score: 21.4
      weight: 0.15
    base: 15.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.94
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 15.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acin/acin-2026-10-11T092650.png
security:
- kind: authentication
  name: Acin Authentication
  slug: acin-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Acin Domain Security
  slug: acin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Acin Vulnerability Disclosure
  slug: acin-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Acin Trust Center
  slug: acin-trust-center
  summary_line: ISO/IEC 27001, Cyber Essentials
slug: acin
tags:
- Company
- Operational Risk
- Risk Management
- Non-Financial Risk
- Financial Services
- Banking
- Compliance
- RegTech
- Benchmarking
- Data Standards
website: https://www.acin.com/
---
