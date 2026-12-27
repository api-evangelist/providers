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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/gnowbe/plans/gnowbe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gnowbe-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.gnowbe.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://gnowbe.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gnowbe.com/pricing
- group: start
  title: ''
  type: Login
  url: https://web.gnowbe.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gnowbe.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gnowbe.com/privacy
- group: operate
  title: ''
  type: HelpCenter
  url: https://gnowbe.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.gnowbe.com/blog
- group: agent
  href: https://artifacts.apis.io/gnowbe/llms/gnowbe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gnowbe-llms.txt
- group: auth
  href: https://artifacts.apis.io/gnowbe/security/gnowbe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gnowbe-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gnowbe/terms/gnowbe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gnowbe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gnowbe/privacy/gnowbe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gnowbe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gnowbe/eligibility/gnowbe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gnowbe-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gnowbe/data-license/gnowbe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gnowbe-data-license.yml
created: '2026-07-17'
description: Gnowbe is an AI-powered workforce enablement and performance platform for enterprise learning, enablement, and alignment. It turns static content and communication into mobile-first microlearning experiences with AI-powered activation and execution tracking, so teams do not just learn but perform. Trusted by 500,000+ learners across 100+ countries, Gnowbe combines authoring, AI content creation, group-based delivery, completion and engagement analytics, and integrations (SSO/SAML, LMS/SCORM, xAPI/LRS, HR systems, Slack, Microsoft Teams, and Zapier's 5,000+ tools). Gnowbe is a portfolio company of 500 Global.
image: https://www.gnowbe.com/images/blog/66e842135014fdff984ea637_logo-opengraph.png
layout: provider
modified: '2026-10-06'
name: Gnowbe
nav: Providers
network: true
overview: 'Gnowbe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Learning, Microlearning, Training, and Enablement.


  Gnowbe''s developer surface includes pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Gnowbe Plans Pricing
  plan_count: 3
  slug: gnowbe-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 18.4
      score: 10.0
      weight: 0.15
    base: 21.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.58
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gnowbe/gnowbe-2026-07-25T215945.png
security:
- kind: domain-security
  name: Gnowbe Domain Security
  slug: gnowbe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gnowbe
tags:
- Company
- Learning
- Microlearning
- Training
- Enablement
- Workforce
- Education
- LMS
- Artificial Intelligence
website: https://gnowbe.com
---
