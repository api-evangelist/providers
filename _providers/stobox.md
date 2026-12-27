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
- description: API for Stobox platform as described in the Guides documentation.
  name: Stobox API
  slug: stobox-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/stobox/plans/stobox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stobox-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/stobox/security/stobox-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/stobox-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/stobox/llms/stobox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stobox-llms.txt
- group: auth
  href: https://artifacts.apis.io/stobox/well-known/stobox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stobox-security.txt
- group: agent
  href: https://artifacts.apis.io/stobox/well-known/stobox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stobox-well-known.yml
- group: other
  href: https://artifacts.apis.io/stobox/hosts/stobox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stobox-hosts.yml
- group: other
  href: https://artifacts.apis.io/stobox/vendors/stobox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stobox-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.stobox.io/terms
- group: operate
  title: ''
  type: Support
  url: https://app.stobox.io/support
- group: start
  title: ''
  type: SignUp
  url: https://app.stobox.io/register?redirect=%2F
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.stobox.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stobox.io/pricing
- group: other
  title: ''
  type: Leadership
  url: https://www.stobox.io/team/gene-deyev
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StoboxTechnologies
- group: docs
  title: ''
  type: Documentation
  url: https://www.stobox.io/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.stobox.io/guides/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.stobox.io/blog
- group: auth
  href: https://artifacts.apis.io/stobox/security/stobox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stobox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stobox/security/stobox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stobox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stobox.io
coverage:
  checked: '2026-12-18'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://www.stobox.io/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-18'
description: 'Stobox is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://www.stobox.io/v18/og/home.89070f71.jpg
layout: provider
modified: '2026-12-18'
name: Stobox
nav: Providers
network: true
overview: 'Stobox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tokenization, Asset Intelligence, Real World Assets, Capital Raising, and Virtual Data Room.


  Stobox''s developer surface includes support, signup flow, pricing, documentation, changelog, engineering blog, and 14 more developer resources.'
plans:
- name: Stobox Plans Pricing
  plan_count: 11
  slug: stobox-plans-pricing
random_paper: 31
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 26.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.46
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stobox Domain Security
  slug: stobox-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Stobox Vulnerability Disclosure
  slug: stobox-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: stobox
tags:
- Tokenization
- Asset Intelligence
- Real World Assets
- Capital Raising
- Virtual Data Room
- Compliance
website: https://www.stobox.io
---
