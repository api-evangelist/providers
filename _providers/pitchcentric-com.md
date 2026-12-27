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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for PitchCentric platform offering AI‑powered podcast outreach tools. Documentation is at https://pitchcentric.com/guides. No public machine‑readable contract was found.
  name: PitchCentric API
  slug: pitchcentric-api
- description: 'PitchCentric API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PitchCentric API
  slug: pitchcentric-com-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/pitchcentric-com/plans/pitchcentric-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pitchcentric-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pitchcentric-com/rules/pitchcentric-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pitchcentric-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pitchcentric-com/vocabulary/pitchcentric-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pitchcentric-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pitchcentric-com/conformance/pitchcentric-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pitchcentric-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pitchcentric-com/llms/pitchcentric-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pitchcentric-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/pitchcentric-com/well-known/pitchcentric-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pitchcentric-com-security.txt
- group: agent
  href: https://artifacts.apis.io/pitchcentric-com/well-known/pitchcentric-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pitchcentric-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pitchcentric-com/hosts/pitchcentric-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pitchcentric-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pitchcentric-com/vendors/pitchcentric-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pitchcentric-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pitchcentric.com/terms
- group: auth
  title: ''
  type: Security
  url: https://pitchcentric.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pitchcentric.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://pitchcentric.com/press
- group: start
  title: ''
  type: Login
  url: https://pitchcentric.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://pitchcentric.com/guides
- group: company
  title: ''
  type: Blog
  url: https://pitchcentric.com/blog
- group: auth
  href: https://artifacts.apis.io/pitchcentric-com/security/pitchcentric-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pitchcentric-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pitchcentric-com/security/pitchcentric-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pitchcentric-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pitchcentric.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://pitchcentric.com/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://pitchcentric.com/help/connect-ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pitchcentric.com/connect-mcp
coverage:
  checked: '2026-11-21'
  detail: Public documentation exists at https://pitchcentric.com/guides but no machine‑readable OpenAPI, GraphQL, or AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://pitchcentric.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PitchCentric provides booking‑intelligence for podcast outreach, offering AI‑powered pitch generation, pod score lookup, booking‑rate calculators and tools to embed guest badges. The platform helps founders, comms teams, agencies and investor relations discover, score and book podcasts that move their pipeline, with free tools and a connect‑MCP integration for AI workflows.
image: https://pitchcentric.com/opengraph.jpg
layout: provider
modified: '2026-11-21'
name: PitchCentric
nav: Providers
network: true
overview: 'PitchCentric is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Podcast Outreach, Booking Intelligence, AI Pitch Generator, Data License, and Managed Booking Service.


  The PitchCentric catalog on APIs.io includes 1 Spectral governance ruleset.


  PitchCentric''s developer surface includes documentation, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: PitchCentric Plans Pricing
  plan_count: 6
  slug: pitchcentric-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: PitchCentric API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: pitchcentric-com-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 31.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.06
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 25.6
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PitchCentric Domain Security
  slug: pitchcentric-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PitchCentric Vulnerability Disclosure
  slug: pitchcentric-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pitchcentric-com
tags:
- Podcast Outreach
- Booking Intelligence
- AI Pitch Generator
- Data License
- Managed Booking Service
website: https://pitchcentric.com/
---
