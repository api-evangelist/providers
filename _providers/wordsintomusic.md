---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Words into Music service.
  name: Words into Music API
  slug: words-into-music-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/wordsintomusic/mcp/wordsintomusic-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/wordsintomusic-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/wordsintomusic/plans/wordsintomusic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wordsintomusic-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/wordsintomusic/cli/wordsintomusic-cli.yml
  title: ''
  type: CLI
  url: cli/wordsintomusic-cli.yml
- group: auth
  href: https://artifacts.apis.io/wordsintomusic/authentication/wordsintomusic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wordsintomusic-authentication.yml
- group: design
  href: https://artifacts.apis.io/wordsintomusic/conformance/wordsintomusic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wordsintomusic-conformance.yml
- group: other
  href: https://artifacts.apis.io/wordsintomusic/overlays/wordsintomusic-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wordsintomusic-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/wordsintomusic/llms/wordsintomusic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wordsintomusic-llms.txt
- group: agent
  href: https://artifacts.apis.io/wordsintomusic/well-known/wordsintomusic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wordsintomusic-well-known.yml
- group: other
  href: https://artifacts.apis.io/wordsintomusic/hosts/wordsintomusic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wordsintomusic-hosts.yml
- group: other
  href: https://artifacts.apis.io/wordsintomusic/vendors/wordsintomusic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wordsintomusic-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wordsintomusic.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wordsintomusic.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://wordsintomusic.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://wordsintomusic.com/sign-in/
- group: company
  title: ''
  type: Blog
  url: https://wordsintomusic.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://wordsintomusic.com/blog/mcp-setup-guide/
- group: docs
  title: ''
  type: APIReference
  url: https://wordsintomusic.com/developers/
- group: auth
  href: https://artifacts.apis.io/wordsintomusic/security/wordsintomusic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wordsintomusic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wordsintomusic.com
- group: docs
  title: ''
  type: Documentation
  url: https://wordsintomusic.com/developers
- group: commercial
  href: https://artifacts.apis.io/wordsintomusic/terms/wordsintomusic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wordsintomusic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wordsintomusic/privacy/wordsintomusic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wordsintomusic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wordsintomusic/eligibility/wordsintomusic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wordsintomusic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wordsintomusic/ai-preferences/wordsintomusic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wordsintomusic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wordsintomusic/data-license/wordsintomusic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wordsintomusic-data-license.yml
created: '2026-10-22'
description: Words into Music offers an AI-powered song generator that transforms user‑provided text or lyrics into downloadable music tracks. Users can describe an idea, select a sound style, and receive a custom song, showcasing the company’s blend of natural‑language processing and audio synthesis technologies. The service is accessible via a web interface and an API, enabling integration into creative workflows and applications.
image: https://wordsintomusic.com/api/og?path=%2F
layout: provider
modified: '2026-10-22'
name: Words into Music
nav: Providers
network: true
overview: 'Words into Music is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Music, Audio, and Generation.


  Words into Music''s developer surface includes CLI, authentication, pricing, engineering blog, getting-started guide, API reference, documentation, and 18 more developer resources.'
plans:
- name: Words into Music Plans Pricing
  plan_count: 6
  slug: wordsintomusic-plans-pricing
random_paper: 26
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 35.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.74
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wordsintomusic/wordsintomusic-2026-11-03T150246.png
security:
- kind: authentication
  name: Words into Music Authentication
  slug: wordsintomusic-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Words into Music Domain Security
  slug: wordsintomusic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wordsintomusic
tags:
- Company
- Artificial Intelligence
- Music
- Audio
- Generation
website: https://wordsintomusic.com
---
