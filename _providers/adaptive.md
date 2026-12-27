---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/adaptive/security/adaptive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adaptive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.adaptive.build/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.adaptive.build/en/
- group: company
  title: ''
  type: Blog
  url: https://www.adaptive.build/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.adaptive.build/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.adaptive.build/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adaptive.build/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adaptive.build/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adaptivezoning
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/adaptive.build/trust/xpiqmk7fyckawjw8ds51w1
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.adaptive.build/product-updates
- group: agent
  href: https://artifacts.apis.io/adaptive/llms/adaptive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adaptive-llms.txt
- group: operate
  href: https://artifacts.apis.io/adaptive/changelog/adaptive-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/adaptive-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adaptive.build
- group: design
  href: https://artifacts.apis.io/adaptive/lifecycle/adaptive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adaptive-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/adaptive/terms/adaptive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adaptive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adaptive/privacy/adaptive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adaptive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adaptive/eligibility/adaptive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adaptive-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/adaptive/data-license/adaptive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adaptive-data-license.yml
created: '2026-07-17'
description: 'Adaptive is an AI-native project accounting platform for the construction industry, backed by Andreessen Horowitz (a16z). The product automates the money side of running construction jobs: accounts payable and bill capture, owner and subcontractor billing, change orders, lien waivers and compliance, draws, work-in-progress (WIP) reporting, and cash-flow forecasting. Adaptive packages this as a set of purpose-built AI "clerk" and analyst agents (AP Clerk, Billing Clerk, Change Order Clerk, Compliance, Field Coordinator, Forecasting Analyst, WIP Analyst) that work alongside a project accountant, and it integrates with construction and accounting systems such as Procore and QuickBooks. Adaptive is a SaaS application rather than a public API provider; as of this profile it publishes no public developer API, OpenAPI, or SDKs, but it does maintain a public product changelog, a help center, and a Vanta trust center. This profile was surfaced as an a16z portfolio company and enriched
  by the API Evangelist pipeline from public sources.'
image: https://www.adaptive.build/og-default.png
layout: provider
modified: '2026-07-17'
name: Adaptive
nav: Providers
network: true
overview: 'Adaptive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Accounting, Project Accounting, and Construction Finance.


  Adaptive''s developer surface includes engineering blog, pricing, signup flow, changelog, and 15 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 20.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.76
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 31.0
  previous_composite: 19.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adaptive/adaptive-2026-07-25T181553.png
security:
- kind: domain-security
  name: Adaptive Domain Security
  slug: adaptive-domain-security
  summary_line: TLSv1.3 · DMARC
slug: adaptive
tags:
- Company
- Construction
- Accounting
- Project Accounting
- Construction Finance
- Accounts Payable
- AI Agents
- Software-as-a-Service
- Fintech
website: https://www.adaptive.build/
---
