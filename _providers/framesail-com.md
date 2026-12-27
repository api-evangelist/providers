---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Framesail AI Agentic Access
  operation_count: 1
  slug: framesail-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: API for Framesail AI video generation platform
  name: Framesail API
  slug: framesail-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/framesail-com/agentic-access/framesail-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/framesail-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/framesail-com/plans/framesail-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/framesail-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/framesail-com/rules/framesail-com-rules.yml
  title: ''
  type: Spectral
  url: rules/framesail-com-rules.yml
- group: design
  href: https://artifacts.apis.io/framesail-com/vocabulary/framesail-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/framesail-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/framesail-com/changelog/framesail-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/framesail-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/framesail-com/conformance/framesail-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/framesail-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/framesail-com/llms/framesail-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/framesail-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/framesail-com/well-known/framesail-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/framesail-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/framesail-com/hosts/framesail-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/framesail-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/framesail-com/vendors/framesail-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/framesail-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://framesail.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://framesail.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://framesail.com/pricing
- group: start
  title: ''
  type: Login
  url: https://framesail.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://framesail.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://framesail.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://framesail.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://framesail.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/framesail
- group: auth
  href: https://artifacts.apis.io/framesail-com/security/framesail-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/framesail-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://framesail.com/
created: '2026-11-08'
description: Framesail AI provides an AI-powered video generation platform that creates long‑form YouTube videos in a user’s style. The service lets creators input a brief and receive a finished, faceless video, targeting content creators who want to automate video production. It emphasizes ease of use, AI‑driven scripting, and customizable branding, aiming to simplify the workflow for YouTubers and marketers.
image: https://framesail.com/opengraph-image?f32465e0f7aa3d33
layout: provider
modified: '2026-11-08'
name: Framesail AI
nav: Providers
network: true
overview: 'Framesail AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video, Automation, and Content Creation.


  The Framesail AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Framesail AI''s developer surface includes changelog, pricing, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Framesail AI Plans Pricing
  plan_count: 5
  slug: framesail-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Framesail AI API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: framesail-com-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 30.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.37
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 83.9
    operational_transparency: 19.0
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/framesail-com/framesail-com-2026-12-08T210704.png
security:
- kind: domain-security
  name: Framesail AI Domain Security
  slug: framesail-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: framesail-com
tags:
- Company
- Artificial Intelligence
- Video
- Automation
- Content Creation
website: https://framesail.com/
---
