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
api_count: 1
apis:
- description: Heyclicky is a consumer macOS application that provides an AI assistant. It does not publish a public developer API.
  name: Heyclicky API
  slug: heyclicky-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/heyclicky/plans/heyclicky-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heyclicky-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/heyclicky/changelog/heyclicky-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/heyclicky-changelog.yml
- group: other
  href: https://artifacts.apis.io/heyclicky/hosts/heyclicky-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heyclicky-hosts.yml
- group: build
  href: https://artifacts.apis.io/heyclicky/integrations/heyclicky-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/heyclicky-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/heyclicky/vendors/heyclicky-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heyclicky-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heyclicky.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heyclicky.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.heyclicky.com/changelog
- group: auth
  href: https://artifacts.apis.io/heyclicky/security/heyclicky-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/heyclicky-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/heyclicky/security/heyclicky-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heyclicky-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heyclicky.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://heyclicky.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://github.com/farzaa/clicky-releases/releases/latest/download/HeyClicky.dmg
- group: operate
  title: ''
  type: Support
  url: mailto:hi@heyclicky.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/farzaa
coverage:
  detail: Heyclicky provides a consumer desktop app and does not publish a public developer API.
  evidence:
  - status: 200
    url: https://www.heyclicky.com/about
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Heyclicky (product name Clicky) is a consumer macOS application from the Y Combinator Spring 2026 batch that puts an AI assistant right next to your cursor. In Talk Mode a hotkey lets you ask about whatever is on screen and get spoken, on-screen guidance; in Agent Mode you can command autonomous agents to build, research, or perform tasks in the background, and it can connect to services like Notion, Gmail, and Calendar. The app is screen-aware, works across any application with no plugins, and ships as a notarized macOS binary distributed via a Sparkle appcast on GitHub. Heyclicky is a consumer desktop product; it does not currently publish a public developer API, SDK, or OpenAPI surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/heyclicky.png
layout: provider
modified: '2026-07-19'
name: Heyclicky
nav: Providers
network: true
overview: 'Heyclicky is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Assistant, macOS, and Desktop.


  Heyclicky''s developer surface includes changelog, pricing, signup flow, support, and 11 more developer resources.'
plans:
- name: Heyclicky Plans Pricing
  plan_count: 3
  slug: heyclicky-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 15.1
      score: 15.1
      weight: 0.15
    base: 21.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.04
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 19.0
  previous_composite: 20.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heyclicky/heyclicky-2026-07-25T221124.png
security:
- kind: domain-security
  name: Heyclicky Domain Security
  slug: heyclicky-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Heyclicky Trust Center
  slug: heyclicky-trust-center
  summary_line: trust center published
slug: heyclicky
tags:
- Company
- Artificial Intelligence
- Assistant
- macOS
- Desktop
- Productivity
- Agents
- Consumer
- Y Combinator
website: https://heyclicky.com/
---
