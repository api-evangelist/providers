---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/blue-j/plans/blue-j-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blue-j-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/blue-j/security/blue-j-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blue-j-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blue-j/security/blue-j-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blue-j-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blue-j/security/blue-j-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blue-j-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bluej.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bluej.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.askbluej.com/
- group: auth
  title: ''
  type: Security
  url: https://www.bluej.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://app.drata.com/trust/9cbd134e-0c38-11ee-865f-029d78a187d9
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bluej.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bluej.com/privacy-notice
- group: operate
  title: ''
  type: Support
  url: https://www.bluej.com/resources
- group: company
  title: ''
  type: Blog
  url: https://www.bluej.com/resources
- group: commercial
  href: https://artifacts.apis.io/blue-j/terms/blue-j-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blue-j-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blue-j/privacy/blue-j-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blue-j-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blue-j/compliance/blue-j-compliance.yml
  title: ''
  type: Attestations
  url: compliance/blue-j-compliance.yml
- group: other
  href: https://artifacts.apis.io/blue-j/eligibility/blue-j-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blue-j-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blue-j/ai-preferences/blue-j-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blue-j-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blue-j/data-license/blue-j-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blue-j-data-license.yml
created: '2026-07-17'
description: Blue J is an AI-powered tax research platform that delivers defensible, source-backed answers to complex tax questions in seconds, drawing on primary law plus Tax Notes and IBFD content. Built for tax professionals, the platform supports advisory, compliance, tax writing, and training workflows, and is trusted by 4,000+ firms including Crowe, RSM, and Larson. Blue J is a SaaS product accessed through its web application at app.askbluej.com; it does not currently publish a public developer API, SDK, or MCP server. This profile was surfaced as a portfolio company of Sapphire Ventures and enriched by the API Evangelist pipeline from Blue J's own public website, security, pricing, and trust-center pages.
image: https://www.bluej.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Blue J
nav: Providers
network: true
overview: 'Blue J is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Tax, Legal, and Research.


  Blue J''s developer surface includes pricing, support, engineering blog, and 16 more developer resources.'
plans:
- name: Blue J Plans Pricing
  plan_count: 2
  slug: blue-j-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 24.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.92
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 25.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blue-j/blue-j-2026-07-25T203430.png
security:
- kind: domain-security
  name: Blue J Domain Security
  slug: blue-j-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Blue J Vulnerability Disclosure
  slug: blue-j-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Blue J Trust Center
  slug: blue-j-trust-center
  summary_line: SOC 2
slug: blue-j
tags:
- Company
- Artificial Intelligence
- Tax
- Legal
- Research
- Compliance
- Software-as-a-Service
- Professional Services
website: https://www.bluej.com/
---
