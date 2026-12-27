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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pairnow.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/pair/plans/pair-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pair-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.pairnow.ai/news
- group: company
  title: ''
  type: Website
  url: https://pairnow.ai
- group: start
  title: ''
  type: SignUp
  url: https://app.pairnow.ai/login
- group: start
  title: ''
  type: Login
  url: https://app.pairnow.ai/login
- group: operate
  title: ''
  type: Support
  url: https://www.pairnow.ai/contact-sales
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.pairnow.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pairnow
- group: auth
  href: https://artifacts.apis.io/pair/security/pair-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pair-domain-security.yml
- group: other
  href: https://artifacts.apis.io/pair/compliance/pair-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pair-compliance.yml
created: '2026-07-17'
description: Pair (formerly Inversity) is an enterprise AI adoption platform that helps organizations build workforce capability in artificial intelligence and measure the return on their AI investment. Pair delivers personalized, hands-on masterclasses grounded in each learner's role, industry, and day-to-day tasks — covering tools such as ChatGPT, Microsoft Copilot, and Claude, plus agentic AI — moving teams from basic AI awareness to measurable adoption. A multi-tier certification path (Fundamentals, Proficiency, Mastery), team adoption dashboards, ROI measurement that tracks time saved and business impact, an AI Showcase for sharing effective workflows, and manager oversight tools round out the platform. Pair is a Seedcamp portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pair.png
layout: provider
modified: '2026-10-06'
name: Pair
nav: Providers
network: true
overview: 'Pair is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Adoption, Training, and Learning and Development.


  Pair''s developer surface includes pricing, engineering blog, signup flow, support, and 7 more developer resources.'
plans:
- name: Pair Plans Pricing
  plan_count: 7
  slug: pair-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 15.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pair/pair-2026-08-07T191314.png
security:
- kind: domain-security
  name: Pair Domain Security
  slug: pair-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pair
tags:
- Company
- Artificial Intelligence
- AI Adoption
- Training
- Learning and Development
- Certification
- Enterprise
- Workforce Enablement
website: https://pairnow.ai
---
