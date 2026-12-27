---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/kairos-health/llms/kairos-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kairos-health-llms.txt
- group: other
  href: https://artifacts.apis.io/kairos-health/hosts/kairos-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kairos-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/kairos-health/integrations/kairos-health-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kairos-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kairos-health/vendors/kairos-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kairos-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kairos-health/security/kairos-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kairos-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kairoshealthai.com
- group: company
  title: ''
  type: Blog
  url: https://kairoshealthai.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://kairoshealthai.com/resources/press
- group: operate
  title: ''
  type: HelpCenter
  url: https://kairoshealthai.com/resources/faqs
- group: company
  title: ''
  type: About
  url: https://kairoshealthai.com/about
- group: start
  title: ''
  type: Login
  url: https://app.kairoshealthai.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kairoshealthai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kairoshealthai.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kairoshealth/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@KairosDentalAI
coverage:
  checked: '2026-12-17'
  detail: kairoshealthai.com is a marketing site for a dental AI receptionist whose llms.txt and sitemap list only practice-management integration pages (Dentrix, Open Dental, Eaglesoft), /developers and /docs return 404, and api.kairoshealthai.com is an unassigned Vercel deployment.
  evidence:
  - status: 404
    url: https://kairoshealthai.com/developers
  - status: 404
    url: https://kairoshealthai.com/docs
  - status: 404
    url: https://api.kairoshealthai.com/
  - status: 200
    url: https://kairoshealthai.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Kairos Health (kairoshealthai.com) builds an AI front-desk platform for dental and orthodontic practices, marketed as "the AI that runs your practice on autopilot". Its AI Receptionist answers inbound calls 24/7, schedules visits, handles patient questions, intake and insurance verification; Outbound AI reaches patients for recalls, reminders and treatment follow-ups; and AI Analytics tracks calls, bookings and follow-ups. It integrates with practice-management systems such as Dentrix, Eaglesoft, Open Dental and Curve Hero. Kairos Health is backed by Y Combinator. No public developer API or documentation is published.
image: https://kairoshealthai.com/images/kairos-share-2026-09.png
layout: provider
modified: '2026-12-17'
name: Kairos Health
nav: Providers
network: true
overview: 'Kairos Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Dental, Artificial Intelligence, and Voice AI.


  Kairos Health''s developer surface includes engineering blog, YouTube channel, and 13 more developer resources.'
plans:
- name: Kairos Health Plans Pricing
  plan_count: 0
  slug: kairos-health-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Kairos Health Rate Limits
  slug: kairos-health-rate-limits
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 12.1
      score: 8.8
      weight: 0.15
    base: 12.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.16
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kairos Health Domain Security
  slug: kairos-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kairos-health
tags:
- Company
- Healthcare
- Dental
- Artificial Intelligence
- Voice AI
- Practice Management
- Patient Scheduling
- Y Combinator
website: https://kairoshealthai.com
---
