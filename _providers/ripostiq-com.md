---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: signal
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
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Ripostiq platform, providing access to courses and interview preparation features.
  name: Ripostiq API
  slug: ripostiq-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ripostiq-com/plans/ripostiq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ripostiq-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ripostiq-com/conformance/ripostiq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ripostiq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ripostiq-com/well-known/ripostiq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ripostiq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ripostiq-com/hosts/ripostiq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ripostiq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ripostiq-com/vendors/ripostiq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ripostiq-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://ripostiq.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://ripostiq.com/get-started
- group: auth
  href: https://artifacts.apis.io/ripostiq-com/security/ripostiq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ripostiq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ripostiq.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://ripostiq.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ripostiq.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ripostiq.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://ripostiq.com/blog
coverage:
  checked: '2026-11-23'
  detail: The provider's documentation pages are rendered via JavaScript, preventing automated retrieval of machine‑readable specs.
  evidence:
  - status: 200
    url: https://ripostiq.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Ripostiq is an AI‑enhanced learning platform that offers interactive courses, interview preparation, mock interviews, and AI‑driven feedback. Users can connect the Ripostiq connector to Claude, ChatGPT, or other assistants to receive real‑time grading, journaling, and skill‑building within the chat. The service provides a free introductory module for each course, with paid subscriptions unlocking full content, practice exams, and credential verification. It emphasizes active learning, AI‑generated critiques, and seamless integration into existing AI workflows.
layout: provider
modified: '2026-11-23'
name: Ripostiq
nav: Providers
network: true
overview: 'Ripostiq is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Education, Learning, Platform, and Interactive.


  Ripostiq''s developer surface includes getting-started guide, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Ripostiq Plans Pricing
  plan_count: 3
  slug: ripostiq-com-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 18.4
      score: 18.4
      weight: 0.15
    base: 22.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.68
  coverage:
    artifact_dirs: 11
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ripostiq Domain Security
  slug: ripostiq-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ripostiq-com
tags:
- Artificial Intelligence
- Education
- Learning
- Platform
- Interactive
website: https://ripostiq.com/
---
