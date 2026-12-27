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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://freddy.coach
  baseurl_source: declared
  description: Read-only REST API for pulling your own health data.
  name: Personal API
  slug: personal-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/freddy-coach/plans/freddy-coach-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freddy-coach-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/freddy-coach/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/freddy-coach/cli/freddy-coach-cli.yml
  title: ''
  type: CLI
  url: cli/freddy-coach-cli.yml
- group: operate
  href: https://artifacts.apis.io/freddy-coach/changelog/freddy-coach-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/freddy-coach-changelog.yml
- group: design
  href: https://artifacts.apis.io/freddy-coach/conformance/freddy-coach-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freddy-coach-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freddy-coach/llms/freddy-coach-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freddy-coach-llms.txt
- group: agent
  href: https://artifacts.apis.io/freddy-coach/well-known/freddy-coach-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freddy-coach-well-known.yml
- group: other
  href: https://artifacts.apis.io/freddy-coach/hosts/freddy-coach-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freddy-coach-hosts.yml
- group: other
  href: https://artifacts.apis.io/freddy-coach/vendors/freddy-coach-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freddy-coach-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://freddy.coach/app/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reThrive-Labs
- group: start
  title: ''
  type: GettingStarted
  url: https://freddy.coach/help/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://freddy.coach/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://freddy.coach/api-docs
- group: auth
  href: https://artifacts.apis.io/freddy-coach/security/freddy-coach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freddy-coach-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freddy.coach/
- group: other
  title: ''
  type: Image
  url: https://freddy.coach/og-image.png?v=20260914
- group: commercial
  title: ''
  type: Pricing
  url: https://freddy.coach/pricing
- group: operate
  title: ''
  type: Support
  url: https://freddy.coach/help
- group: company
  title: ''
  type: Blog
  url: https://freddy.coach/articles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freddy.coach/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freddy.coach/privacy
created: '2026-11-09'
description: Freddy Health Data Server provides a unified platform to collect, store, and access personal health and performance data from a wide range of sources including Garmin, Apple Health, Health Connect, and many more. Users can integrate their data with AI assistants like ChatGPT and Claude, export it for personal use, or build applications on top of the Personal API. The service offers free and paid plans, emphasizing data ownership, privacy, and seamless integration across devices and AI tools.
image: https://freddy.coach/og-image.png?v=20260914
layout: provider
modified: '2026-11-09'
name: freddy Health Data Server
nav: Providers
network: true
overview: 'freddy Health Data Server is listed with 1 API on the [APIs.io](https://apis.io/) network: Personal API. Tagged areas include Health, Data, Artificial Intelligence, Integration, and Privacy.


  freddy Health Data Server''s developer surface includes CLI, changelog, getting-started guide, API reference, pricing, support, engineering blog, and 15 more developer resources.'
plans:
- name: freddy Health Data Server Plans Pricing
  plan_count: 3
  slug: freddy-coach-plans-pricing
random_paper: 33
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    base: 41.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.64
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 41.1
    developer_ergonomics: 41.2
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 41.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/freddy-coach/freddy-coach-2026-12-08T210726.png
security:
- kind: domain-security
  name: freddy Health Data Server Domain Security
  slug: freddy-coach-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freddy-coach
tags:
- Health
- Data
- Artificial Intelligence
- Integration
- Privacy
website: https://freddy.coach/
---
