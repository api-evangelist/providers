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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: VibeBooking provides AI-powered booking integration, documented at the developer portal.
  name: VibeBooking API
  slug: vibebooking-api
- baseURL: https://docs.vibebooking.ai
  baseurl_source: declared
  description: VibeBooking API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: VibeBooking API
  slug: vibebooking-ai-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/vibebooking-ai/plans/vibebooking-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vibebooking-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vibebooking-ai/rules/vibebooking-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/vibebooking-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/vibebooking-ai/vocabulary/vibebooking-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vibebooking-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vibebooking-ai/conformance/vibebooking-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vibebooking-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vibebooking-ai/llms/vibebooking-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibebooking-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/vibebooking-ai/well-known/vibebooking-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vibebooking-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vibebooking-ai/hosts/vibebooking-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vibebooking-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/vibebooking-ai/vendors/vibebooking-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vibebooking-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibebooking.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibebooking.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://vibebooking.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://console.vibebooking.ai/sign-in
- group: company
  title: ''
  type: Blog
  url: https://vibebooking.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vibebooking.ai/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.vibebooking.ai/
- group: auth
  href: https://artifacts.apis.io/vibebooking-ai/security/vibebooking-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibebooking-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibebooking.ai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.vibebooking.ai/mcp
  - status: 200
    url: https://vibebooking.ai/
  reason: partner-login
  state: gated
created: '2026-11-28'
description: 'vibebooking-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://vibebooking.ai/og-ja.png
layout: provider
modified: '2026-11-28'
name: VibeBooking
nav: Providers
network: true
overview: 'VibeBooking is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Lodging and Reservation System.


  The VibeBooking catalog on APIs.io includes 1 Spectral governance ruleset.


  VibeBooking''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: VibeBooking Plans Pricing
  plan_count: 3
  slug: vibebooking-ai-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: VibeBooking API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: vibebooking-ai-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 27.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.31
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.8
    catalog_earned_first_party: 12.0
    catalog_gap: 75.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 13.3
    developer_ergonomics: 23.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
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
- kind: domain-security
  name: VibeBooking Domain Security
  slug: vibebooking-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vibebooking-ai
tags:
- Lodging
- Reservation System
website: https://vibebooking.ai/
---
