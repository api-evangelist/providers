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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Rubiic provides an AI‑powered creative platform with an API accessible via its MCP; documentation is gated behind login.
  name: Rubiic API
  slug: rubiic-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/rubiic-com/mcp/rubiic-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/rubiic-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rubiic-com/well-known/rubiic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rubiic-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rubiic-com/hosts/rubiic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rubiic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rubiic-com/vendors/rubiic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rubiic-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://rubiic.com/login
- group: auth
  href: https://artifacts.apis.io/rubiic-com/security/rubiic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rubiic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rubiic.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://rubiic.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rubiic.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rubiic.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://rubiic.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rubiic
- group: commercial
  href: https://artifacts.apis.io/rubiic-com/terms/rubiic-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rubiic-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rubiic-com/privacy/rubiic-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rubiic-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rubiic-com/eligibility/rubiic-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rubiic-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rubiic-com/ai-preferences/rubiic-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rubiic-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rubiic-com/data-license/rubiic-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rubiic-com-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: API specification URLs redirect to a login page, requiring authentication.
  evidence:
  - status: 200
    url: https://rubiic.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-10-30'
description: Rubiic is an AI‑powered creative platform that enables users to generate videos, graphics, GIFs, and animations through conversational prompts. Users can think out loud, try a direction, and change their mind, with free signup credits and paid credit packs or a subscription plan. Rubiic integrates with coding agents via its MCP, supporting Cursor, Claude Code, Codex, and VS Code, offering step‑by‑step setup and copyable configurations. It positions itself as a creative partner from idea to finished media.
image: https://rubiic.com/rubiic-flat-mark-og.png
layout: provider
modified: '2026-10-30'
name: rubiic-com
nav: Providers
network: true
overview: 'rubiic-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Creative, Video Generation, Graphics, and Automation.


  rubiic-com''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
plans:
- name: rubiic-com Plans Pricing
  plan_count: 4
  slug: rubiic-com-plans-pricing
- name: rubiic-com Plans
  plan_count: 0
  slug: rubiic-com-plans
random_paper: 2
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 22.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.07
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.0
    operational_transparency: 4.8
  previous_composite: 21.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rubiic-com/rubiic-com-2026-11-03T142509.png
security:
- kind: domain-security
  name: rubiic-com Domain Security
  slug: rubiic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rubiic-com
tags:
- Artificial Intelligence
- Creative
- Video Generation
- Graphics
- Automation
- MCP
website: https://rubiic.com/
---
