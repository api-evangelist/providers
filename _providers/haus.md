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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/haus/security/haus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/haus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/haus/security/haus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/haus/security/haus-trust-center.yml
  title: ''
  type: Compliance
  url: security/haus-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.haus.io/
- group: company
  title: ''
  type: About
  url: https://www.haus.io/about
- group: company
  title: ''
  type: Blog
  url: https://www.haus.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.haus.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.haus.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.haus.io/
- group: start
  title: ''
  type: Login
  url: https://app.haus.io/login
- group: start
  title: ''
  type: SignUp
  url: https://www.haus.io/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://haus.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://haus.io/legal/privacy-policy
- group: auth
  title: ''
  type: SecurityContact
  url: mailto:security@haus.io
- group: auth
  href: https://artifacts.apis.io/haus/security/haus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/haus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/haus/security/haus-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/haus-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/haus/llms/haus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/haus-llms.txt
- group: commercial
  href: https://artifacts.apis.io/haus/plans/haus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/haus-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/haus/lifecycle/haus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/haus-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/haus/terms/haus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/haus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/haus/privacy/haus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/haus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/haus/eligibility/haus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/haus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/haus/ai-preferences/haus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/haus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/haus/data-license/haus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/haus-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Haus ships only a login-gated SaaS app at app.haus.io — there is no API host in DNS at all (api, developer, docs, graph, gateway, public-api and six more candidate subdomains are all NXDOMAIN), the 40-URL sitemap contains no developer or reference page, the four published pricing tiers offer no API access, and Haus's own llms.txt indexes 45 marketing, blog and case-study pages without naming a single developer resource.
  evidence:
  - status: 200
    url: https://www.haus.io/llms.txt
  - status: 200
    url: https://www.haus.io/pricing
  - status: 404
    url: https://www.haus.io/openapi.json
  - status: 404
    url: https://app.haus.io/openapi.json
  - status: 404
    url: https://www.haus.io/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Haus is an AI-powered causal marketing measurement platform that helps enterprise brands quantify the true incrementality of their advertising spend. The platform runs on-demand geo-based incrementality experiments (treatment vs. holdout groups), causal media mix modeling (MMM) grounded in experimental data, and daily causal attribution reporting, so marketers can see which channels actually drive revenue. Haus reports running thousands of experiments annually across tens of billions of dollars in optimized ad spend for customers such as FanDuel, Intuit, Wayfair, and Coursera. Founded by former Google economists, Haus is backed by Insight Partners.
image: https://cdn.prod.website-files.com/636c27cea6bf2a38e9eea317/698cc912d640157690a26208_og%20image%20-%20home%20-%201600.jpg
layout: provider
modified: '2026-08-12'
name: Haus
nav: Providers
network: true
overview: 'Haus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Analytics, Incrementality, and Measurements.


  Haus'' developer surface includes engineering blog, pricing, support, signup flow, and 20 more developer resources.'
plans:
- name: Haus Plans Pricing
  plan_count: 4
  slug: haus-plans-pricing
random_paper: 33
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 27.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.61
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 30.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/haus/haus-2026-07-25T220755.png
security:
- kind: domain-security
  name: Haus Domain Security
  slug: haus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Haus Vulnerability Disclosure
  slug: haus-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Haus Trust Center
  slug: haus-trust-center
  summary_line: SOC 2, ISO 27001
slug: haus
tags:
- Company
- Marketing
- Analytics
- Incrementality
- Measurements
- Attribution
- Media Mix Modeling
- Causal Inference
- Advertising
- MarTech
website: https://www.haus.io/
---
