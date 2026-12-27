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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Fast Surveys offers an API documented on their pricing page, describing endpoints for surveys, widgets, AI generation, and analytics.
  name: Fast Surveys API
  slug: fast-surveys-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/fast-surveys-com/plans/fast-surveys-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fast-surveys-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fast-surveys-com/changelog/fast-surveys-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fast-surveys-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/fast-surveys-com/llms/fast-surveys-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fast-surveys-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fast-surveys-com/well-known/fast-surveys-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fast-surveys-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fast-surveys-com/hosts/fast-surveys-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fast-surveys-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fast-surveys.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fast-surveys.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://fast-surveys.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://fast-surveys.com/press/
- group: start
  title: ''
  type: Login
  url: https://fast-surveys.com/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://fast-surveys.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://fast-surveys.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://fast-surveys.com/use-cases/freelancers-agencies/agency-client-onboarding-process-surveys/
- group: auth
  href: https://artifacts.apis.io/fast-surveys-com/security/fast-surveys-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fast-surveys-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fast-surveys.com/
coverage:
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://fast-surveys.com/pricing/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Fast Surveys provides a flexible online survey builder designed for solo creators, small businesses, and scaling teams. Users can create powerful surveys, embed feedback widgets, and leverage AI for instant survey setup and response summarization. The platform offers analytics, custom forms, and white‑label options, delivering up to 50 free responses per survey and paid plans for higher volume.
image: https://wayyy-assets.s3.amazonaws.com/og-images/og-image.png
layout: provider
modified: '2026-11-08'
name: Fast Surveys
nav: Providers
network: true
overview: 'Fast Surveys is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Surveys, Feedback, Artificial Intelligence, and Analytics.


  Fast Surveys'' developer surface includes changelog, pricing, engineering blog, getting-started guide, and 11 more developer resources.'
plans:
- name: Fast Surveys Plans Pricing
  plan_count: 2
  slug: fast-surveys-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 24.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.79
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 23.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fast Surveys Domain Security
  slug: fast-surveys-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fast-surveys-com
tags:
- Company
- Surveys
- Feedback
- Artificial Intelligence
- Analytics
website: https://fast-surveys.com/
---
