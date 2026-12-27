---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
asyncapis:
- description: ''
  name: Supply Wisdom Webhooks
  slug: supply-wisdom-webhooks
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.supplywisdom.com/product
- group: auth
  href: https://artifacts.apis.io/supply-wisdom/security/supply-wisdom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supply-wisdom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.supplywisdom.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.supplywisdom.com/product
- group: operate
  title: ''
  type: Support
  url: https://www.supplywisdom.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.supplywisdom.com/resources
- group: start
  title: ''
  type: Login
  url: https://app.supplywisdom.com/dashboard
- group: start
  title: ''
  type: SignUp
  url: https://www.supplywisdom.com/book-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.supplywisdom.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.supplywisdom.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://supplywisdom.trust.site
- group: auth
  title: ''
  type: Compliance
  url: https://supplywisdom.trust.site
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/supplywisdom
- group: agent
  href: https://artifacts.apis.io/supply-wisdom/well-known/supply-wisdom-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/supply-wisdom-well-known.yml
- group: design
  href: https://artifacts.apis.io/supply-wisdom/conformance/supply-wisdom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supply-wisdom-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/supply-wisdom/plans/supply-wisdom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supply-wisdom-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/supply-wisdom/rate-limits/supply-wisdom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/supply-wisdom-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/supply-wisdom/asyncapi/supply-wisdom-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/supply-wisdom-webhooks.yml
- group: build
  href: https://artifacts.apis.io/supply-wisdom/packages/supply-wisdom-packages.yml
  title: ''
  type: Packages
  url: packages/supply-wisdom-packages.yml
- group: design
  href: https://artifacts.apis.io/supply-wisdom/lifecycle/supply-wisdom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/supply-wisdom-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/supply-wisdom/llms/supply-wisdom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supply-wisdom-llms.txt
- group: commercial
  href: https://artifacts.apis.io/supply-wisdom/terms/supply-wisdom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/supply-wisdom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/supply-wisdom/privacy/supply-wisdom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/supply-wisdom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/supply-wisdom/compliance/supply-wisdom-compliance.yml
  title: ''
  type: Attestations
  url: compliance/supply-wisdom-compliance.yml
- group: other
  href: https://artifacts.apis.io/supply-wisdom/eligibility/supply-wisdom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/supply-wisdom-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/supply-wisdom/data-license/supply-wisdom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/supply-wisdom-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: Supply Wisdom's entire platform is the tenant app at app.supplywisdom.com — the 222-URL sitemap on www.supplywisdom.com contains no developer, API or documentation page, docs.supplywisdom.com does not resolve, and the product page advertises webhook notifications and "fully integrated into your GRC solution" while publishing no reference, payload schema or spec for either, so the entire integration surface is reachable only from inside a paid tenant.
  evidence:
  - status: 200
    url: https://www.supplywisdom.com/product
  - status: 200
    url: https://www.supplywisdom.com/sitemap.xml
  - status: 200
    url: https://api.supplywisdom.com/openapi.json
  - status: 200
    url: https://api.supplywisdom.com/this-path-should-not-exist-xyz123
  - status: 404
    url: https://www.supplywisdom.com/openapi.json
  - status: 200
    url: https://app.supplywisdom.com/dashboard
  reason: customer-only-docs
  state: gated
created: '2026-08-29'
description: Supply Wisdom is a third-party and location risk intelligence SaaS platform that continuously monitors suppliers, vendors and operating locations across financial, cyber, compliance, ESG, operational, nth-party and geopolitical risk domains. The product is sold in three subscription shapes — Real-time Alerts, Comprehensive Intelligence (in-depth reports across 350+ risk metrics with 12-month look-back snapshots) and Continuous Monitoring (real-time coverage with AI-driven auto actions, configurable dashboards, and email, Slack and webhook notifications) — and is positioned to feed an organisation's existing GRC stack rather than replace it, with named partnerships into Archer, Aravo, Certa, IBM OpenPages, OneTrust, Black Kite, Fusion Risk Management and SecurityScorecard. The platform itself is a tenant application at app.supplywisdom.com; no public developer portal, API reference or machine-readable contract is published on any Supply Wisdom host.
finops:
- has_sources: true
  method: derived
  name: Supply Wisdom Finops
  primary_unit: ''
  service_category: ''
  slug: supply-wisdom-finops
  template: true
image: https://framerusercontent.com/images/7wsvue431VgrTWr0Lbz2EG1OsE.png
layout: provider
modified: '2026-08-29'
name: Supply Wisdom
nav: Providers
network: true
overview: 'Supply Wisdom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Risk Management, Third-Party Risk Management, Supply Chain, and Governance Risk and Compliance.


  The Supply Wisdom catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Supply Wisdom''s developer surface includes pricing, documentation, support, engineering blog, signup flow, and 21 more developer resources.'
plans:
- name: Supply Wisdom Plans Pricing
  plan_count: 0
  slug: supply-wisdom-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Supply Wisdom Rate Limits
  slug: supply-wisdom-rate-limits
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 34.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 35.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supply-wisdom/supply-wisdom-2026-09-02T161305.png
security:
- kind: domain-security
  name: Supply Wisdom Domain Security
  slug: supply-wisdom-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Supply Wisdom Trust Center
  slug: supply-wisdom-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: supply-wisdom
tags:
- Company
- Risk Management
- Third-Party Risk Management
- Supply Chain
- Governance Risk and Compliance
- Monitoring
- Supplier Risk
- Operational Resilience
- ESG
website: https://www.supplywisdom.com/
---
