---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Prelim REST API provides read‑only access to job seeker and employer data, including job listings, screens, transcripts and analytics.
  name: Prelim REST API
  slug: prelim-rest-api
- baseURL: https://api.prelim.chat
  baseurl_source: declared
  description: 'Prelim API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Prelim API
  slug: prelim-chat-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/prelim-chat/plans/prelim-chat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prelim-chat-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prelim-chat/rules/prelim-chat-rules.yml
  title: ''
  type: Spectral
  url: rules/prelim-chat-rules.yml
- group: design
  href: https://artifacts.apis.io/prelim-chat/vocabulary/prelim-chat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prelim-chat-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/prelim-chat/conventions/prelim-chat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prelim-chat-conventions.yml
- group: auth
  href: https://artifacts.apis.io/prelim-chat/authentication/prelim-chat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prelim-chat-authentication.yml
- group: design
  href: https://artifacts.apis.io/prelim-chat/conformance/prelim-chat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prelim-chat-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prelim-chat/llms/prelim-chat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prelim-chat-llms.txt
- group: agent
  href: https://artifacts.apis.io/prelim-chat/well-known/prelim-chat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prelim-chat-well-known.yml
- group: other
  href: https://artifacts.apis.io/prelim-chat/hosts/prelim-chat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prelim-chat-hosts.yml
- group: other
  href: https://artifacts.apis.io/prelim-chat/vendors/prelim-chat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prelim-chat-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.prelim.chat/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.prelim.chat/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://prelim.chat/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/prelim-chat/security/prelim-chat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prelim-chat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prelim.chat/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prelim.chat/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prelim.chat/terms
- group: company
  title: ''
  type: Blog
  url: https://www.prelim.chat/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.prelim.chat/#contact
coverage:
  checked: '2026-11-21'
  detail: Documentation is public but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL spec was found.
  evidence:
  - status: 200
    url: https://www.prelim.chat/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Prelim is a job‑matching platform that lets job seekers create a free resume through a conversational chat interface and then matches them to thousands of open positions across the United States. The service is operated by CMG Labs and is offered at no cost to job seekers, while employers pay to screen applicants using short chat interviews. Prelim emphasizes privacy, deleting user data within 30 days of inactivity, and does not sell personal information.
image: https://www.prelim.chat/opengraph-image?ed2c54805e68191f
layout: provider
modified: '2026-11-21'
name: Prelim
nav: Providers
network: true
overview: 'Prelim is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Job Matching, Resume Builder, Privacy Focus, and AI Chat.


  The Prelim catalog on APIs.io includes 1 Spectral governance ruleset.


  Prelim''s developer surface includes authentication, documentation, getting-started guide, engineering blog, and 15 more developer resources.'
plans:
- name: Prelim Plans Pricing
  plan_count: 5
  slug: prelim-chat-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Prelim API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: prelim-chat-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 30.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.77
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Prelim Authentication
  slug: prelim-chat-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Prelim Domain Security
  slug: prelim-chat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prelim-chat
tags:
- Job Matching
- Resume Builder
- Privacy Focus
- AI Chat
website: https://prelim.chat/
---
