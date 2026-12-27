---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://events.analytics.helika.io
  baseurl_source: declared
  description: The Events API from Helika — 1 operation(s) for events.
  name: Helika Events API
  slug: helika-events-api
artifact_total: 6
collections:
- collection_type: open
  name: Helika Analytics Service Events API
  slug: open-helika-events-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.helika.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.helika.io/feed/
- group: other
  href: https://artifacts.apis.io/helika/overlays/helika-events-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/helika-events-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.helika.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.helika.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.helika.io/docs/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.helika.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.helika.io/reference/create_event_v1_events_post
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getlidar
- group: start
  title: ''
  type: Login
  url: https://platform.helika.io/
- group: operate
  title: ''
  type: Support
  url: https://www.helika.io/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.helika.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.helika.io/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/helika/llms/helika-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helika-llms.txt
- group: build
  href: https://artifacts.apis.io/helika/packages/helika-packages.yml
  title: ''
  type: Packages
  url: packages/helika-packages.yml
- group: build
  href: https://artifacts.apis.io/helika/packages/helika-packages.yml
  title: ''
  type: SDKs
  url: packages/helika-packages.yml
- group: agent
  href: https://artifacts.apis.io/helika/mcp/helika-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/helika-mcp.yml
- group: auth
  href: https://artifacts.apis.io/helika/security/helika-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helika-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/helika/authentication/helika-authentication.yml
  title: ''
  type: Authentication
  url: authentication/helika-authentication.yml
- group: design
  href: https://artifacts.apis.io/helika/conventions/helika-conventions.yml
  title: ''
  type: Conventions
  url: conventions/helika-conventions.yml
- group: design
  href: https://artifacts.apis.io/helika/errors/helika-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/helika-problem-types.yml
- group: design
  href: https://artifacts.apis.io/helika/conformance/helika-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helika-conformance.yml
- group: design
  href: https://artifacts.apis.io/helika/lifecycle/helika-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/helika-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/helika/data-model/helika-data-model.yml
  title: ''
  type: DataModel
  url: data-model/helika-data-model.yml
- group: agent
  href: https://artifacts.apis.io/helika/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/helika/terms/helika-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/helika-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/helika/privacy/helika-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/helika-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/helika/eligibility/helika-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/helika-eligibility.yml
created: '2026-07-17'
description: Helika is a game and brand analytics platform, originally built for web3 and blockchain games, that helps studios, sports teams, and entertainment brands collect, unify, and act on player and community engagement data. Its Analytics Service API ingests gameplay and engagement events through a single events endpoint authenticated with an x-api-key header, and is instrumented by first-party Unity, Unreal Engine, and Web SDKs. Helika has since expanded into Helika Evolve, an AI-character platform that lets IP owners deploy brand-safe interactive characters across Discord, web, and social channels. Helika is a Pantera Capital portfolio company operating in the crypto and gaming sector.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/helika.png
layout: provider
modified: '2026-10-06'
name: Helika
nav: Providers
network: true
overview: 'Helika publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Events API. Tagged areas include Company, Cryptocurrency, Gaming, Analytics, and Game Analytics.


  The Helika catalog on APIs.io includes 1 Spectral governance ruleset.


  Helika''s developer surface includes engineering blog, documentation, getting-started guide, API reference, support, authentication, and 22 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Helika API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: helika-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.73
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 48.1
    developer_ergonomics: 56.4
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 40.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/helika/helika-2026-07-25T220913.png
security:
- kind: authentication
  name: Helika Authentication
  slug: helika-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Helika Domain Security
  slug: helika-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Send analytics events to Helika
  slug: helika-send-events
  url: https://artifacts.apis.io/helika/skills/helika-send-events.md
slug: helika
tags:
- Company
- Cryptocurrency
- Gaming
- Analytics
- Game Analytics
- Web3
- Event
- Artificial Intelligence
- SDK
- Player Data
website: https://www.helika.io/
---
