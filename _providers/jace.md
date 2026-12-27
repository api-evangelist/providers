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
- description: API for Jace AI email assistant, providing endpoints for email drafting, labeling, and workflow automation.
  name: Jace AI API
  slug: jace-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/jace/plans/jace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jace-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jace/changelog/jace-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jace-changelog.yml
- group: design
  href: https://artifacts.apis.io/jace/conformance/jace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jace-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jace/llms/jace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jace-llms.txt
- group: auth
  href: https://artifacts.apis.io/jace/well-known/jace-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jace-app-security.txt
- group: agent
  href: https://artifacts.apis.io/jace/well-known/jace-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jace-well-known.yml
- group: other
  href: https://artifacts.apis.io/jace/hosts/jace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jace-hosts.yml
- group: other
  href: https://artifacts.apis.io/jace/vendors/jace-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jace-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://jace.ai/press
- group: start
  title: ''
  type: Login
  url: https://app.jace.ai/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://jace.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://jace.ai/docs/guides-getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/jace/security/jace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jace.ai/
- group: company
  title: ''
  type: Blog
  url: https://jace.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://jace.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://jace.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jace.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jace.ai/privacy
coverage:
  checked: '2026-12-04'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://jace.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Jace AI provides an AI‑powered email assistant for Gmail and Outlook, drafting replies in the user’s voice, automatically labeling, sorting, and integrating with tools like Slack, Notion, and HubSpot. The service aims to save professionals time by automating email composition, workflow triggers, and intelligent inbox management, offering a free starter tier and paid plans for businesses.
image: https://jace.ai/og-image-v2.webp
layout: provider
modified: '2026-12-04'
name: Jace AI
nav: Providers
network: true
overview: 'Jace AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Email, Productivity, and Integration.


  Jace AI''s developer surface includes changelog, getting-started guide, engineering blog, documentation, pricing, and 15 more developer resources.'
plans:
- name: Jace AI Plans Pricing
  plan_count: 2
  slug: jace-plans-pricing
random_paper: 3
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 27.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.31
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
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
screenshot: https://apis.io/screenshots/jace/jace-2026-12-08T221524.png
security:
- kind: domain-security
  name: Jace AI Domain Security
  slug: jace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jace
tags:
- Company
- Artificial Intelligence
- Email
- Productivity
- Integration
website: https://jace.ai/
---
