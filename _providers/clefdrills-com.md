---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only tools that AI assistants such as ChatGPT can call through Clef's MCP endpoint at clefdrills.com/mcp -- finding Clef guides, transposing chord symbols, spelling chords as piano notes, and map
  name: Clef MCP Server
  slug: clef-mcp-server
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/clefdrills-com/integrations/clefdrills-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clefdrills-com-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/clefdrills-com/plans/clefdrills-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clefdrills-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clefdrills-com/conventions/clefdrills-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clefdrills-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/clefdrills-com/llms/clefdrills-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clefdrills-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/clefdrills-com/mcp/clefdrills-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clefdrills-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/clefdrills-com/hosts/clefdrills-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clefdrills-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/clefdrills-com/vendors/clefdrills-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clefdrills-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://clefdrills.com/guides/
- group: auth
  href: https://artifacts.apis.io/clefdrills-com/security/clefdrills-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clefdrills-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clefdrills.com/
- group: company
  title: ''
  type: About
  url: https://clefdrills.com/about/
- group: company
  title: ''
  type: Blog
  url: https://clefdrills.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://clefdrills.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clefdrills.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clefdrills.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/clefdrills-com/terms/clefdrills-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clefdrills-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clefdrills-com/privacy/clefdrills-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clefdrills-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clefdrills-com/eligibility/clefdrills-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clefdrills-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clefdrills-com/ai-preferences/clefdrills-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clefdrills-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clefdrills-com/data-license/clefdrills-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clefdrills-com-data-license.yml
created: '2026-11-04'
description: Clef (clefdrills.com) is an independent piano sight-reading trainer app for iPhone and iPad, made by indie app maker Mel Owen and on the App Store since July 2026. It offers 15 practice tracks (treble and bass notes, intervals, chords, key signatures, scales and arpeggios) in roughly three-minute daily sessions scheduled with FSRS spaced repetition, with on-screen or MIDI keyboard input. Focused treble and bass drills are free; full access is a 7-day trial then $59.99/year, $9.99/month or $99.99 lifetime. Clef also publishes read-only AI-assistant tools (guide search, chord transposition, chord spelling, guitar-tab-to-piano mapping) through an MCP endpoint at clefdrills.com/mcp that needs no account.
image: https://clefdrills.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at clefdrills.com over streamable HTTP; 4 tools listed.
  name: Clef MCP Server
  slug: clef-music-tools
modified: '2026-11-04'
name: Clef
nav: Providers
network: true
overview: 'Clef is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music Education, Piano, Sight Reading, and Mobile App.


  Clef''s developer surface includes documentation, engineering blog, support, and 17 more developer resources.'
plans:
- name: Clef Plans Pricing
  plan_count: 4
  slug: clefdrills-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Clef Rate Limits
  slug: clefdrills-com-rate-limits
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 22.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.76
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Clef Authentication
  slug: clefdrills-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Clef Domain Security
  slug: clefdrills-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: clefdrills-com
tags:
- Company
- Music Education
- Piano
- Sight Reading
- Mobile App
- iOS
- MIDI
- MCP
website: https://clefdrills.com/
---
