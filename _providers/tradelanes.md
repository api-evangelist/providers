---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://tradelanes.co/
- group: company
  title: ''
  type: Blog
  url: https://www.tradelanes.co/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.tradelanes.co/blog/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tradelanes.co/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tradelanes.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tradelanes.co/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.tradelanes.co/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TradeLanes
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tradelanes/
- group: start
  title: ''
  type: Login
  url: https://elane.tradelanes.co/
- group: auth
  title: ''
  type: Security
  url: https://www.tradelanes.co/disclosure
- group: auth
  href: https://artifacts.apis.io/tradelanes/security/tradelanes-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tradelanes-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tradelanes/security/tradelanes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradelanes-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/tradelanes/changelog/tradelanes-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tradelanes-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://www.tradelanes.co/release-notes
- group: agent
  href: https://artifacts.apis.io/tradelanes/llms/tradelanes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradelanes-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tradelanes/terms/tradelanes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tradelanes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tradelanes/privacy/tradelanes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tradelanes-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tradelanes/eligibility/tradelanes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tradelanes-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tradelanes/ai-preferences/tradelanes-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tradelanes-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tradelanes/data-license/tradelanes-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tradelanes-data-license.yml
created: '2026-07-17'
description: TradeLanes is a trade execution and operational-intelligence platform for U.S. exporters, freight forwarders, and drayage teams. Its Vessel Schedule Report (VSR) delivers a daily delta-only view of ERD and CY cutoff changes across 40+ U.S. container terminals, Ava adds decision intelligence that evaluates whether a schedule change affects a specific booking (safe-to-commit / safe-to-dispatch), and the eLane Trade Execution Suite manages shipments, documents, and tasks. A Techstars portfolio company headquartered in Walnut Creek, CA; no public developer API is documented.
image: https://www.tradelanes.co/hubfs/Assets%20-%202023/eybrow-logo.png
layout: provider
modified: '2026-07-21'
name: TradeLanes
nav: Providers
network: true
overview: 'TradeLanes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Shipping, Trade, and Supply Chain.


  TradeLanes'' developer surface includes engineering blog, pricing, support, changelog, release notes, and 16 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 20.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.18
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 28.6
  previous_composite: 21.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tradelanes/tradelanes-2026-09-02T164053.png
security:
- kind: domain-security
  name: TradeLanes Domain Security
  slug: tradelanes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TradeLanes Vulnerability Disclosure
  slug: tradelanes-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: tradelanes
tags:
- Company
- Logistics
- Shipping
- Trade
- Supply Chain
- Export
- Vessel Schedules
- Freight Forwarding
website: https://tradelanes.co/
---
