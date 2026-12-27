---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/secondsight/security/secondsight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secondsight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.secondsight.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.secondsight.ai/pricing-new/
- group: start
  title: ''
  type: Login
  url: https://www.secondsight.ai/login/
- group: start
  title: ''
  type: SignUp
  url: https://www.secondsight.ai/request-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.secondsight.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.secondsight.ai/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.secondsight.ai/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.secondsight.ai/insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.secondsight.ai/feed/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.secondsight.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.secondsight.ai/security/
- group: auth
  title: ''
  type: Compliance
  url: https://www.secondsight.ai/security/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/second-sight-for-cyberinsurance
- group: agent
  href: https://artifacts.apis.io/secondsight/llms/secondsight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/secondsight-llms.txt
- group: commercial
  href: https://artifacts.apis.io/secondsight/plans/secondsight-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/secondsight-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/secondsight/rate-limits/secondsight-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/secondsight-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/secondsight/lifecycle/secondsight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/secondsight-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/secondsight/conformance/secondsight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/secondsight-conformance.yml
- group: auth
  href: https://artifacts.apis.io/secondsight/security/secondsight-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/secondsight-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/secondsight/security/secondsight-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/secondsight-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/secondsight/terms/secondsight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/secondsight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/secondsight/privacy/secondsight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/secondsight-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/secondsight/eligibility/secondsight-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/secondsight-eligibility.yml
coverage:
  checked: '2026-08-26'
  detail: SecondSight ships its cyber-insurance AI only as three logged-in SaaS workbenches; the 40-page sitemap on www.secondsight.ai contains no developer, API, docs or integration page, /developers/ /docs/ /integrations/ all 404, and the one live API host api.secondsight.ai answers every unauthenticated path — including /openapi.json, /swagger.json, /graphql and /mcp — with the same JSON 404 body {"error":"requested path is invalid"}.
  evidence:
  - status: 404
    url: https://api.secondsight.ai/openapi.json
  - status: 404
    url: https://www.secondsight.ai/developers/
  - status: 404
    url: https://www.secondsight.ai/.well-known/agent-card.json
  - status: 403
    url: https://forgeglobal.com/secondsight_stock/
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: SecondSight is a Bloomington, Indiana software company building a "vertical AI" operating system for cyber insurance and digital risk. Its Digital Risk Management Platform packages three SaaS surfaces — Company Workbench (digital asset inventory, privacy and vulnerability scanning, insurability preparation), Broker Workbench (client management, auto-complete applications, quote/bind automation, book value and portfolio analytics) and Underwriter Workbench (risk prediction, portfolio balancing, mitigation) — alongside Exposurescape, a digital-telematics engine for exposure detection and catastrophic-event forecasting. The company was founded in 2019, came out of stealth in 2022 with a seed round led by Tim Crown, and sells to brokers, carriers, MGUs and reinsurers. SecondSight publishes pricing, a SOC 2 security commitments page and a Better Stack status page for its Risk Workbench service, but as of this pass it operates no public developer program — no developer portal, API
  reference, SDK, or machine-readable contract of any kind is published.
image: https://www.secondsight.ai/wp-content/uploads/2023/01/second-sight-logo.svg
layout: provider
modified: '2026-08-26'
name: SecondSight
nav: Providers
network: true
overview: 'SecondSight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Cyber Insurance, Insurtech, and Risk Management.


  SecondSight''s developer surface includes pricing, signup flow, support, engineering blog, and 20 more developer resources.'
plans:
- name: SecondSight Plans Pricing
  plan_count: 0
  slug: secondsight-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: SecondSight Rate Limits
  slug: secondsight-rate-limits
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.85
      facet: regulatory
      mean: 16.6
      score: 22.3
      weight: 0.15
    base: 16.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.93
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 16.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 22.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/secondsight/secondsight-2026-09-02T154706.png
security:
- kind: domain-security
  name: SecondSight Domain Security
  slug: secondsight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SecondSight Vulnerability Disclosure
  slug: secondsight-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: SecondSight Trust Center
  slug: secondsight-trust-center
  summary_line: SOC 2
slug: secondsight
tags:
- Company
- Insurance
- Cyber Insurance
- Insurtech
- Risk Management
- Cybersecurity
- Underwriting
- Artificial Intelligence
- Analytics
website: https://www.secondsight.ai/
---
