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
  band: agent-aware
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sendhey provides an AI‑native sharing platform with programmable endpoints for publishing and managing AI‑generated content. Documentation is at https://sendhey.app/docs/mcp-publish.
  name: Sendhey API
  slug: sendhey-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sendhey-app/plans/sendhey-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendhey-app-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/sendhey-app/security/sendhey-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sendhey-app-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/sendhey-app/llms/sendhey-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendhey-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/sendhey-app/well-known/sendhey-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sendhey-app-security.txt
- group: agent
  href: https://artifacts.apis.io/sendhey-app/well-known/sendhey-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendhey-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/sendhey-app/hosts/sendhey-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendhey-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/sendhey-app/vendors/sendhey-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sendhey-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/sendhey-app/packages/sendhey-app-packages.yml
  title: ''
  type: SDKs
  url: packages/sendhey-app-packages.yml
- group: build
  href: https://artifacts.apis.io/sendhey-app/packages/sendhey-app-packages.yml
  title: ''
  type: Packages
  url: packages/sendhey-app-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendhey.app/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendhey.app/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sendhey.app/pricing
- group: start
  title: ''
  type: Login
  url: https://sendhey.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://sendhey.app/docs/mcp-publish
- group: company
  title: ''
  type: Blog
  url: https://sendhey.app/blog
- group: auth
  href: https://artifacts.apis.io/sendhey-app/security/sendhey-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sendhey-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sendhey-app/security/sendhey-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendhey-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendhey.app/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://sendhey.app/mcp
  - status: 401
    url: https://sendhey.app/api/graphql
  - status: 200
    url: https://sendhey.app/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: Sendhey provides an AI‑native sharing platform that lets users create gated, trackable links for any AI‑generated work. It supports integration with Claude and ChatGPT, offering a client‑delivery layer that ensures trust and control over shared AI artifacts. The service includes features like password protection, usage analytics, and customizable sharing options for consultants, founders, product teams, and agencies.
image: https://sendhey.app/og/home.png
layout: provider
modified: '2026-11-24'
name: sendhey
nav: Providers
network: true
overview: 'sendhey is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sharing, Platform, Claude, and ChatGPT.


  sendhey''s developer surface includes pricing, documentation, engineering blog, and 15 more developer resources.'
plans:
- name: sendhey Plans Pricing
  plan_count: 2
  slug: sendhey-app-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 23.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.51
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: sendhey Domain Security
  slug: sendhey-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: sendhey Vulnerability Disclosure
  slug: sendhey-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sendhey-app
tags:
- Artificial Intelligence
- Sharing
- Platform
- Claude
- ChatGPT
website: https://sendhey.app/
---
