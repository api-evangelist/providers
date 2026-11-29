---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.0
  scored_at: '2026-11-28'
api_count: 2
apis:
- description: 'Following the Fiserv merger, legacy First Data API products are now hosted on the Fiserv developer portal. These include Commerce Hub, Payeezy, and Bolt for merchant payment acceptance, tokenization, '
  name: Fiserv Developer (First Data Legacy)
  slug: fiserv-developer
- description: The First Data Gateway, marketed by Fiserv as the Internet Payment Gateway (IPG) and documented on the Fiserv developer portal as the IPGNA product. A card, ACH and wallet transaction API covering pay
  name: First Data Gateway (IPG)
  slug: first-data-gateway
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/first-data/finops/first-data-finops.yml
  title: ''
  type: FinOps
  url: finops/first-data-finops.yml
- group: auth
  href: https://artifacts.apis.io/first-data/security/first-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/first-data-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/firstdata
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/first-data-corporation
- group: company
  title: ''
  type: Website
  url: https://www.fiserv.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.fiserv.com
- group: build
  href: https://artifacts.apis.io/first-data/packages/first-data-packages.yml
  title: ''
  type: Packages
  url: packages/first-data-packages.yml
- group: build
  href: https://artifacts.apis.io/first-data/packages/first-data-packages.yml
  title: ''
  type: SDKs
  url: packages/first-data-packages.yml
- group: auth
  href: https://artifacts.apis.io/first-data/authentication/first-data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/first-data-authentication.yml
- group: design
  href: https://artifacts.apis.io/first-data/conventions/first-data-conventions.yml
  title: ''
  type: Conventions
  url: conventions/first-data-conventions.yml
- group: design
  href: https://artifacts.apis.io/first-data/conventions/first-data-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/first-data-conventions.yml
- group: design
  href: https://artifacts.apis.io/first-data/errors/first-data-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/first-data-problem-types.yml
- group: build
  href: https://artifacts.apis.io/first-data/errors/first-data-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/first-data-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/first-data/lifecycle/first-data-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/first-data-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/first-data/lifecycle/first-data-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/first-data-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/first-data/sandbox/first-data-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/first-data-sandbox.yml
- group: design
  href: https://artifacts.apis.io/first-data/components/first-data-components.yml
  title: ''
  type: Components
  url: components/first-data-components.yml
- group: design
  href: https://artifacts.apis.io/first-data/conformance/first-data-conformance.yml
  title: ''
  type: Conformance
  url: conformance/first-data-conformance.yml
- group: agent
  href: https://artifacts.apis.io/first-data/llms/first-data-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/first-data-llms.txt
- group: commercial
  href: https://artifacts.apis.io/first-data/plans/first-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/first-data-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/first-data/rate-limits/first-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/first-data-rate-limits.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.fiserv.com/product/IPGNA
- group: operate
  title: ''
  type: Support
  url: https://developer.fiserv.com/support
- group: design
  href: https://artifacts.apis.io/first-data/data-model/first-data-data-model.yml
  title: ''
  type: DataModel
  url: data-model/first-data-data-model.yml
created: '2025-03-01'
description: First Data was a global payment technology solutions company providing merchant transaction processing, financial institution services, and prepaid services before merging with Fiserv in 2019. Legacy First Data API products including Payeezy, Bolt, and Commerce Hub are now part of the Fiserv developer portal.
finops:
- has_sources: true
  method: generated
  name: First Data (Fiserv) Finops
  primary_unit: ''
  service_category: Payments
  slug: first-data-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/first-data.png
layout: provider
modified: '2026-09-09'
name: First Data (Fiserv)
nav: Providers
network: true
overview: 'First Data (Fiserv) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Merchant Services, Financial Services, Transaction Processing, and Fortune 500.


  First Data (Fiserv)''s developer surface includes authentication, sandbox, API reference, support, and 20 more developer resources.'
plans:
- name: First Data (Fiserv) Plans Pricing
  plan_count: 2
  slug: first-data-plans-pricing
press:
- date: ''
  title: Powering the AI Era
  url: https://www.goldmansachs.com/what-we-do/investment-banking/insights/articles/powering-the-ai-era/report.pdf
- date: ''
  title: Fiserv Embarks on 2-Year AI Transformation with IBM ...
  url: https://www.linkedin.com/posts/josephbutler1_fiserv-projectelevate-ai-activity-7429911576381661184-OHJq
- date: ''
  title: Press Releases
  url: https://www.googlecloudpresscorner.com/ai-infrastructure?l=100
- date: ''
  title: Applied Digital Advances AI Factory Buildout with Second ...
  url: https://ir.applieddigital.com/news-events/press-releases/detail/135/applied-digital-advances-ai-factory-buildout-with-second
- date: ''
  title: First Data Center Project Gains Permitting Council's FAST ...
  url: https://www.permitting.gov/newsroom/press-releases/first-data-center-project-gains-permitting-councils-fast-41-coverage
random_paper: 19
rate_limits:
- limit_count: 1
  name: First Data (Fiserv) Rate Limits
  slug: first-data-rate-limits
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.65
      facet: regulatory
      mean: 19.5
      score: 15.2
      weight: 0.15
    base: 16.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.78
  coverage:
    artifact_dirs: 21
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 35.7
    discoverability: 57.1
    operational_transparency: 16.7
  previous_composite: 15.8
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/first-data/first-data-2026-06-20T181236.png
security:
- kind: authentication
  name: First Data (Fiserv) Authentication
  slug: first-data-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: First Data (Fiserv) Domain Security
  slug: first-data-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: first-data
tags:
- Payments
- Merchant Services
- Financial Services
- Transaction Processing
- Fortune 500
website: https://www.fiserv.com
---
