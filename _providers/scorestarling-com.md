---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/scorestarling-com/plans/scorestarling-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scorestarling-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scorestarling-com/changelog/scorestarling-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scorestarling-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/scorestarling-com/authentication/scorestarling-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scorestarling-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/scorestarling-com/llms/scorestarling-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scorestarling-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/scorestarling-com/well-known/scorestarling-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scorestarling-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scorestarling-com/hosts/scorestarling-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scorestarling-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scorestarling-com/vendors/scorestarling-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scorestarling-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://scorestarling.com/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://scorestarling.com/mcp/setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ScoreStarling
- group: auth
  href: https://artifacts.apis.io/scorestarling-com/security/scorestarling-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scorestarling-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scorestarling.com/
- group: docs
  title: ''
  type: Documentation
  url: https://scorestarling.com/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://scorestarling.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://scorestarling.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://scorestarling.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scorestarling.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scorestarling.com/terms
created: '2026-11-23'
description: ScoreStarling provides an AI-powered sheet music assistant that can transcribe, arrange, and transform audio recordings, videos, PDFs, and other music sources into editable sheet music, MIDI, guitar tabs, and more. Users can upload recordings or links, specify desired changes such as key transposition or simplification, and receive instant, high-quality sheet music outputs. The platform also offers tools for batch processing, integration with AI assistants, and a web-based editor for fine-tuning scores.
image: https://scorestarling.com/assets/social.png?v=73517b887b
layout: provider
modified: '2026-11-23'
name: ScoreStarling
nav: Providers
network: true
overview: 'ScoreStarling is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Artificial Intelligence, Sheet Music, Transcription, and Arrangement.


  ScoreStarling''s developer surface includes changelog, authentication, getting-started guide, documentation, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: ScoreStarling Plans Pricing
  plan_count: 2
  slug: scorestarling-com-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 24.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.28
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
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
- kind: authentication
  name: ScoreStarling Authentication
  slug: scorestarling-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ScoreStarling Domain Security
  slug: scorestarling-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scorestarling-com
tags:
- Music
- Artificial Intelligence
- Sheet Music
- Transcription
- Arrangement
website: https://scorestarling.com/
---
