---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Helical MCP API provides endpoints for model listing, dataset upload, job execution, and more.
  name: Helical MCP API
  slug: mcp-api
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/helical/cli/helical-cli.yml
  title: ''
  type: CLI
  url: cli/helical-cli.yml
- group: agent
  href: https://artifacts.apis.io/helical/well-known/helical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helical-well-known.yml
- group: other
  href: https://artifacts.apis.io/helical/hosts/helical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helical-hosts.yml
- group: other
  href: https://artifacts.apis.io/helical/vendors/helical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/helical/security/helical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.helical.bio/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.helical.bio/plugin
- group: docs
  title: ''
  type: Documentation
  url: https://www.helical.bio/plugin/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.helical.bio/plugin/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.helical.bio/plugin/cookbooks/getting-started-with-helical-mcp
- group: operate
  title: ''
  type: Support
  url: https://console.helical.bio/contact
- group: company
  title: ''
  type: Blog
  url: https://www.helical.bio/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/helicalAI/helical
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.helical.bio/plugin/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.helical.bio/plugin/privacy
- group: commercial
  href: https://artifacts.apis.io/helical/terms/helical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/helical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/helical/privacy/helical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/helical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/helical/eligibility/helical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/helical-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/helical/ai-preferences/helical-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/helical-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/helical/data-license/helical-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/helical-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/helicalai/heli-plugin
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.helical.bio/mcp
  - status: 200
    url: https://www.helical.bio/
  reason: partner-login
  state: gated
created: '2026-10-29'
description: Helical turns your data into biological intelligence for target identification and biomarker discovery. Your models and the intelligence they capture stay yours. Helical provides a virtual AI lab for drug discovery, enabling users to teach biological foundation models with proprietary data, run target and biomarker workflows, and assess cross-species translation with evidence to prioritize experiments.
image: https://www.helical.bio/brand/og.jpg
layout: provider
modified: '2026-10-29'
name: Helical
nav: Providers
network: true
overview: 'Helical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Artificial Intelligence, Drug Discovery, and Bioinformatics.


  Helical''s developer surface includes CLI, documentation, API reference, getting-started guide, support, engineering blog, and 15 more developer resources.'
plans:
- name: Helical Plans Pricing
  plan_count: 0
  slug: helical-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Helical Rate Limits
  slug: helical-rate-limits
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 25.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.42
  coverage:
    artifact_dirs: 28
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 59.8
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.4
  provenance:
    conformance: unknown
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
screenshot: https://apis.io/screenshots/helical/helical-2026-11-03T133335.png
security:
- kind: authentication
  name: Helical Authentication
  slug: helical-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Helical Domain Security
  slug: helical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helical
tags:
- Company
- Biotechnology
- Artificial Intelligence
- Drug Discovery
- Bioinformatics
- Platform
website: https://www.helical.bio/
---
