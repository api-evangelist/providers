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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/korushield-com/plans/korushield-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/korushield-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/korushield-com/hosts/korushield-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/korushield-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/korushield-com/vendors/korushield-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/korushield-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://korushield.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://korushield.com/status/
- group: auth
  title: ''
  type: Security
  url: https://korushield.com/security/
- group: operate
  title: ''
  type: Roadmap
  url: https://korushield.com/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://korushield.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://korushield.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KoruShield
- group: auth
  href: https://artifacts.apis.io/korushield-com/security/korushield-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/korushield-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://korushield.com/
- group: docs
  title: ''
  type: Documentation
  url: https://korushield.com/features/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/korushield/koru-shield-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/korushield/koru-shield-codex-plugin
- group: start
  title: ''
  type: GettingStarted
  url: https://korushield.com/setup/
- group: commercial
  title: ''
  type: Pricing
  url: https://korushield.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://korushield.com/how-it-works/
coverage:
  checked: '2026-11-14'
  detail: No OpenAPI, GraphQL or other machine‑readable contract was found despite probing known hosts.
  evidence:
  - status: 0
    url: https://api.korushield.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Koru Shield provides family‑safe encrypted DNS that blocks scams, malware, ads, and trackers before they reach your screen. It offers a free always‑on protection plan that can be set up in about a minute, delivering secure, ad‑free browsing for users worldwide.
image: https://korushield.com/og/og-home.png
layout: provider
modified: '2026-11-14'
name: Koru Shield
nav: Providers
network: true
overview: 'Koru Shield is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include DNS, Security, Privacy, Advertising, and Family-safe.


  Koru Shield''s developer surface includes engineering blog, documentation, getting-started guide, pricing, support, and 13 more developer resources.'
plans:
- name: Koru Shield Plans Pricing
  plan_count: 3
  slug: korushield-com-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 26.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.22
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 48.2
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/korushield-com/korushield-com-2026-12-08T223401.png
security:
- kind: domain-security
  name: Koru Shield Domain Security
  slug: korushield-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: korushield-com
tags:
- DNS
- Security
- Privacy
- Advertising
- Family-safe
- Company
website: https://korushield.com/
---
