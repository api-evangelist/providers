---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/univerbal/plans/univerbal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/univerbal-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/univerbal/security/univerbal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/univerbal-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/univerbal/hosts/univerbal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/univerbal-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://www.univerbal.app/security
- group: auth
  href: https://artifacts.apis.io/univerbal/security/univerbal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/univerbal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.univerbal.app/
- group: company
  title: ''
  type: Blog
  url: https://blog.univerbal.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.univerbal.app/business
- group: operate
  title: ''
  type: Support
  url: https://www.univerbal.app/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.univerbal.app/extended-faq
- group: start
  title: ''
  type: Login
  url: https://chat.univerbal.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.univerbal.app/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.univerbal.app/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.univerbal.app/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Univerbal ships an AI language-tutor app (iOS, Android, web at chat.univerbal.app) and per-seat business plans, but its site, FAQ, business and security pages name no API, SDK or developer docs, and no OpenAPI, GraphQL, MCP, llms.txt or agent card answered on univerbal.app, www, chat, blog or go hosts.
  evidence:
  - status: 200
    url: https://www.univerbal.app/
  - status: 200
    url: https://www.univerbal.app/business
  - status: 404
    url: https://www.univerbal.app/llms.txt
  - status: 200
    url: https://chat.univerbal.app/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Univerbal (Univerbal GmbH, Zurich, Switzerland; Y Combinator-backed) makes an AI language tutor for real conversation practice: learners pick or create a scenario, speak or type in one of 20+ languages, and get instant corrections and a personalised curriculum, on iOS, Android and the web. Univerbal for Business sells per-person seats to classrooms and workplaces. It publishes no public API, SDK or developer program.'
image: https://framerusercontent.com/assets/I06phiLtF8q1i4NkocnVPRhqPNQ.png
layout: provider
modified: '2026-12-24'
name: Univerbal
nav: Providers
network: true
overview: 'Univerbal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Language Learning, Education, Artificial Intelligence, and Conversational AI.


  Univerbal''s developer surface includes engineering blog, pricing, support, and 11 more developer resources.'
plans:
- name: Univerbal Plans Pricing
  plan_count: 3
  slug: univerbal-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 18.4
      score: 23.8
      weight: 0.15
    base: 19.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.61
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Univerbal Domain Security
  slug: univerbal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Univerbal Vulnerability Disclosure
  slug: univerbal-vulnerability-disclosure
  summary_line: contact published
slug: univerbal
tags:
- Company
- Language Learning
- Education
- Artificial Intelligence
- Conversational AI
- Consumer App
- Switzerland
website: https://www.univerbal.app/
---
