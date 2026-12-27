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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/ember/security/ember-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ember-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ember/security/ember-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ember-domain-security.yml
- group: company
  title: Ember.js Website
  type: Website
  url: https://emberjs.com/
- group: docs
  title: Guides
  type: Documentation
  url: https://guides.emberjs.com/release/
- group: docs
  title: API Reference
  type: APIReference
  url: https://api.emberjs.com/
- group: company
  title: Blog
  type: Blog
  url: https://blog.emberjs.com/
- group: build
  title: GitHub Repository
  type: SourceCode
  url: https://github.com/emberjs/ember.js
- group: operate
  title: Releases
  type: ReleaseNotes
  url: https://github.com/emberjs/ember.js/releases
- group: operate
  title: Discussion Forum
  type: Forums
  url: https://discuss.emberjs.com/
- group: other
  title: Discord Community
  type: Chat
  url: https://discord.gg/emberjs
- group: docs
  title: Ember CLI
  type: Documentation
  url: https://cli.emberjs.com/release/
- group: build
  title: Ember Data
  type: SourceCode
  url: https://github.com/emberjs/data
- group: agent
  title: ''
  type: LlmsText
  url: https://api.emberjs.com/llms.txt
created: '2026-03-16'
description: Ember.js is a productive, battle-tested JavaScript framework for building modern web applications. It includes Ember CLI for scaffolding and builds, a best-in-class router with async data loading, the Ember Data layer, a three-level testing framework, the Glimmer rendering engine, and a six-week release cycle that emphasizes stability and easy upgrades through automated codemods.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ember.png
layout: provider
modified: '2026-04-28'
name: Ember
nav: Providers
network: true
overview: 'Ember is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Framework, Frontend, JavaScript, and Web Development.


  Ember''s developer surface includes documentation, API reference, engineering blog, release notes, and 9 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 13.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.75
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 46.4
    operational_transparency: 28.6
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ember/ember-2026-06-20T180626.png
security:
- kind: domain-security
  name: Ember Domain Security
  slug: ember-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Ember Vulnerability Disclosure
  slug: ember-vulnerability-disclosure
  summary_line: no policy recorded
slug: ember
tags:
- Framework
- Frontend
- JavaScript
- Web Development
website: https://emberjs.com/
---
