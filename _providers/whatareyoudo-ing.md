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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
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
  score: 34.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Whatcha personal diary service, enabling integration of diary entries, images, and AI sketches.
  name: Whatcha API
  slug: whatcha-api
- description: Whatcha API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Whatcha API
  slug: whatareyoudo-ing-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/whatareyoudo-ing/rules/whatareyoudo-ing-rules.yml
  title: ''
  type: Spectral
  url: rules/whatareyoudo-ing-rules.yml
- group: design
  href: https://artifacts.apis.io/whatareyoudo-ing/vocabulary/whatareyoudo-ing-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whatareyoudo-ing-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/whatareyoudo-ing/cli/whatareyoudo-ing-cli.yml
  title: ''
  type: CLI
  url: cli/whatareyoudo-ing-cli.yml
- group: design
  href: https://artifacts.apis.io/whatareyoudo-ing/conformance/whatareyoudo-ing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whatareyoudo-ing-conformance.yml
- group: agent
  href: https://artifacts.apis.io/whatareyoudo-ing/well-known/whatareyoudo-ing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whatareyoudo-ing-well-known.yml
- group: other
  href: https://artifacts.apis.io/whatareyoudo-ing/hosts/whatareyoudo-ing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whatareyoudo-ing-hosts.yml
- group: other
  href: https://artifacts.apis.io/whatareyoudo-ing/vendors/whatareyoudo-ing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whatareyoudo-ing-vendors.yml
- group: auth
  href: https://artifacts.apis.io/whatareyoudo-ing/security/whatareyoudo-ing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whatareyoudo-ing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whatareyoudo.ing/
- group: company
  title: ''
  type: Blog
  url: https://whatareyoudo.ing/ja/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://whatareyoudo.ing/experience-wiki/getting-started
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whatareyoudo.ing/privacy
- group: operate
  title: ''
  type: Support
  url: https://whatareyoudo.ing/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whatareyoudo.ing/terms
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract discovered despite documentation pages.
  evidence:
  - status: 0
    url: https://api.whatareyoudo.ing/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Whatcha provides a personal diary service that lets users capture daily thoughts, images, and AI‑generated sketches. The platform emphasizes privacy, giving users control over their data with clear retention policies and the ability to export or delete entries. It offers a web interface, mobile apps, and an API for developers to integrate diary functionality into their own services. Whatcha aims to be a secure, user‑friendly space for personal expression and creative experimentation.
image: https://whatareyoudo.ing/assets/brand/og.png
layout: provider
modified: '2026-11-28'
name: Whatcha
nav: Providers
network: true
overview: 'Whatcha is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Diary, Personal Data, Privacy, and Productivity.


  The Whatcha catalog on APIs.io includes 1 Spectral governance ruleset.


  Whatcha''s developer surface includes CLI, engineering blog, getting-started guide, support, and 10 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Whatcha API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: whatareyoudo-ing-rules
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 19.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.66
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Whatcha Domain Security
  slug: whatareyoudo-ing-domain-security
  summary_line: TLSv1.3
slug: whatareyoudo-ing
tags:
- Diary
- Personal Data
- Privacy
- Productivity
website: https://whatareyoudo.ing/
---
