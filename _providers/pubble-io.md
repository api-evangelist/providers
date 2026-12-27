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
    operation_distinctiveness: false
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Pubble provides a real-time audience engagement platform with APIs for live Q&A, blogging, polls, and more.
  name: Pubble API
  slug: pubble-api
- description: 'Pubble API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Pubble API
  slug: pubble-io-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/pubble-io/capabilities/pubble-io-capability-edges.yml
  title: Pubble Business Capability Map
  type: CapabilityMap
  url: capabilities/pubble-io-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/pubble-io/rules/pubble-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pubble-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pubble-io/vocabulary/pubble-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pubble-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pubble-io/conformance/pubble-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pubble-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pubble-io/llms/pubble-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pubble-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/pubble-io/well-known/pubble-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pubble-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pubble-io/hosts/pubble-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pubble-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pubble-io/security/pubble-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pubble-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pubble.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.pubble.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.pubble.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.pubble.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pubble.io/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.pubble.io/contact
- group: company
  title: ''
  type: Blog
  url: https://www.pubble.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pubble.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pubble.io/legal
coverage:
  checked: '2026-11-22'
  detail: Documentation pages are JavaScript‑rendered SPAs, providing no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.pubble.io/docs/getting-started
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Pubble provides a real-time audience engagement platform for media, events, and corporate communications. Its suite includes live Q&A, live blogging, match center, slide casting, polls, and a superapp for corporate events. Pubble enables brands to connect with audiences across web, mobile, and TV, offering scalable, accessible widgets and a robust API for seamless integration. The platform supports up to 100,000 concurrent users per event and integrates with major CMS and client platforms, delivering high‑performance, customizable engagement solutions.
layout: provider
modified: '2026-11-22'
name: Pubble
nav: Providers
network: true
overview: 'Pubble is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Audience Engagement, Real-Time, Media, Event, and Corporate.


  The Pubble catalog on APIs.io includes 1 Spectral governance ruleset.


  Pubble''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 12 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Pubble API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: pubble-io-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 25.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.26
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 11.9
    developer_ergonomics: 44.2
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
  name: Pubble Domain Security
  slug: pubble-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pubble-io
tags:
- Audience Engagement
- Real-Time
- Media
- Event
- Corporate
website: https://www.pubble.io/
---
