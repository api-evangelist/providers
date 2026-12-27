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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Otto travel assistant (no public contract discovered)
  name: Otto API
  slug: otto-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ottotheagent-com/llms/ottotheagent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ottotheagent-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ottotheagent-com/well-known/ottotheagent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ottotheagent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ottotheagent-com/hosts/ottotheagent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ottotheagent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ottotheagent-com/vendors/ottotheagent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ottotheagent-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.ottotheagent.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ottotheagent
- group: auth
  href: https://artifacts.apis.io/ottotheagent-com/security/ottotheagent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ottotheagent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ottotheagent.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ottotheagent.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.ottotheagent.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.ottotheagent.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.ottotheagent.com/api/mcp
  - status: 401
    url: https://api.ottotheagent.com/mcp
  - status: 200
    url: https://ottotheagent.com/
  reason: partner-login
  state: gated
created: '2026-11-20'
description: Otto is an AI-powered personal travel assistant that automates business travel booking, expense management, and itinerary adjustments. Founded by former Expedia executives, the platform learns user preferences to provide seamless flight, hotel, and car reservations, while offering real‑time support and personalized recommendations for corporate travelers.
image: https://cdn.prod.website-files.com/66a3f21f29ff63a621916d75/66bf960f6341ffd1f32158cb_opengraphPSD.jpg
layout: provider
modified: '2026-11-20'
name: Otto
nav: Providers
network: true
overview: 'Otto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Artificial Intelligence, Software-as-a-Service, Business Travel, and Automation.


  Otto''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 13.1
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
  name: Otto Domain Security
  slug: ottotheagent-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ottotheagent-com
tags:
- Travel
- Artificial Intelligence
- Software-as-a-Service
- Business Travel
- Automation
- Company
website: https://ottotheagent.com/
---
