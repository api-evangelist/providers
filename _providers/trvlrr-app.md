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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/trvlrr-app/plans/trvlrr-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trvlrr-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/trvlrr-app/llms/trvlrr-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trvlrr-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/trvlrr-app/well-known/trvlrr-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trvlrr-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/trvlrr-app/hosts/trvlrr-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trvlrr-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/trvlrr-app/vendors/trvlrr-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trvlrr-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trvlrr-app/security/trvlrr-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trvlrr-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trvlrr.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://trvlrr.app/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trvlrr.app/privacy
- group: operate
  title: ''
  type: Support
  url: https://trvlrr.app/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trvlrr.app/terms
coverage:
  checked: '2026-11-27'
  detail: GraphQL endpoint https://api.trvlrr.app/api/graphql returns 401 unauthorized, indicating the API is behind authentication.
  evidence:
  - status: 401
    url: https://api.trvlrr.app/api/graphql
  reason: auth-required
  state: gated
created: '2026-11-27'
description: Trvlrr is a private travel journal made in Sydney by Sanjay Bhagia, who has been travelling since leaving home to study in Stockholm in 2008. It offers a travel journal and trip planner for iPhone, Android and the web, allowing users to forward booking emails to build itineraries, keep every trip, and track every country visited. The service emphasizes privacy, with data stored securely and options for users to export or delete their data.
image: https://trvlrr.app/img/og/trvlrr-passport.jpg
layout: provider
modified: '2026-11-27'
name: Trvlrr
nav: Providers
network: true
overview: 'Trvlrr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Journals, Planner, and Privacy.


  Trvlrr''s developer surface includes pricing, support, and 9 more developer resources.'
plans:
- name: Trvlrr Plans Pricing
  plan_count: 2
  slug: trvlrr-app-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trvlrr Domain Security
  slug: trvlrr-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trvlrr-app
tags:
- Company
- Travel
- Journals
- Planner
- Privacy
website: https://trvlrr.app/
---
