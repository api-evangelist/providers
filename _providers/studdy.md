---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
- group: design
  href: https://artifacts.apis.io/studdy/components/studdy-components.yml
  title: ''
  type: Components
  url: components/studdy-components.yml
- group: other
  href: https://artifacts.apis.io/studdy/hosts/studdy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/studdy-hosts.yml
- group: other
  href: https://artifacts.apis.io/studdy/vendors/studdy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/studdy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/studdy/security/studdy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/studdy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.studdyai.com
- group: start
  title: ''
  type: Login
  url: https://studdyai.com/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://studdyai.com/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://studdyai.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://studdyai.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://studdyai.com/contact
- group: company
  title: ''
  type: Partners
  url: https://studdyai.com/partnerships
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/studdy-ai-pocket-tutor/id6450114499
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=ai.studdy.app.android
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/studdy_ai
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/yhPXPgTZNh
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://studdyai.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: 'Studdy''s partnerships page advertises an API-key-driven embeddable Studdy Widget for LMS and curriculum partners, but the only route to it is a Contact Sales button: studdyai.com publishes no developer docs, API reference, llms.txt or SDK, and no api host answers.'
  evidence:
  - status: 200
    url: https://studdyai.com/partnerships
  - status: 404
    url: https://studdyai.com/llms.txt
  - status: 404
    url: https://studdyai.com/pricing
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: 'Studdy (Studdy AI, Inc.) is a Y Combinator-backed AI whiteboard tutor: students upload notes, slides, PDFs, textbooks, homework or lecture video and an AI tutor teaches the material step by step on an interactive whiteboard, answers interruptions, and generates practice questions, from algebra to organic chemistry and NCLEX prep. It ships a web app and iOS/Android apps, and offers schools, curriculum companies, LMS providers and tutoring centers an embeddable, white-label Studdy Widget through a sales-led partnership program. No public API documentation, OpenAPI contract, SDK or MCP server is published.'
image: https://studdyai.com/og-image.png
layout: provider
modified: '2026-12-23'
name: Studdy
nav: Providers
network: true
overview: 'Studdy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Artificial Intelligence, and Tutoring.


  Studdy''s developer surface includes signup flow, support, and 14 more developer resources.'
plans:
- name: Studdy Plans Pricing
  plan_count: 0
  slug: studdy-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Studdy Rate Limits
  slug: studdy-rate-limits
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 18.4
      score: 12.4
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Studdy Domain Security
  slug: studdy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: studdy
tags:
- Company
- Education
- EdTech
- Artificial Intelligence
- Tutoring
- Mobile App
- Students
website: https://www.studdyai.com
---
