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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/rapportscore-ai/plans/rapportscore-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rapportscore-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.rapportscore.ai/security
- group: agent
  href: https://artifacts.apis.io/rapportscore-ai/llms/rapportscore-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rapportscore-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/rapportscore-ai/well-known/rapportscore-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rapportscore-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/rapportscore-ai/well-known/rapportscore-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rapportscore-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rapportscore-ai/hosts/rapportscore-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rapportscore-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rapportscore-ai/vendors/rapportscore-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rapportscore-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.rapportscore.ai/signup?theme=system
- group: company
  title: ''
  type: Newsroom
  url: https://www.rapportscore.ai/press
- group: auth
  href: https://artifacts.apis.io/rapportscore-ai/security/rapportscore-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rapportscore-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rapportscore-ai/security/rapportscore-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapportscore-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rapportscore.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.rapportscore.ai/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rapportscore.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.rapportscore.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.rapportscore.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.rapportscore.ai/privacy.html
coverage:
  checked: '2026-11-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite public documentation pages.
  evidence:
  - status: 200
    url: https://www.rapportscore.ai/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Rapport Score provides AI‑driven conversation analysis for coaches and training organizations. It turns recorded voice and video calls into actionable feedback, lessons, and practice exercises, helping clients improve communication skills. The platform supports Zoom, Google Meet, Microsoft Teams, Webex, GoTo and Slack, offering real‑time insights, skill‑building belts, and detailed reports for individuals and teams.
image: https://www.rapportscore.ai/social/home.png
layout: provider
modified: '2026-11-22'
name: Rapport Score
nav: Providers
network: true
overview: 'Rapport Score is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Coaching, Conversation Analysis, Feedback, and Training.


  Rapport Score''s developer surface includes signup flow, documentation, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Rapport Score Plans Pricing
  plan_count: 2
  slug: rapportscore-ai-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 19.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rapport Score Domain Security
  slug: rapportscore-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Rapport Score Trust Center
  slug: rapportscore-ai-trust-center
  summary_line: SOC 2
slug: rapportscore-ai
tags:
- Artificial Intelligence
- Coaching
- Conversation Analysis
- Feedback
- Training
website: https://rapportscore.ai/
---
