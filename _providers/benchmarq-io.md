---
access_model:
  confidence: medium
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: deployed
    delegated_identity: served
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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/benchmarq-io/plans/benchmarq-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/benchmarq-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/benchmarq-io/changelog/benchmarq-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/benchmarq-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/benchmarq-io/security/benchmarq-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/benchmarq-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/benchmarq-io/llms/benchmarq-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/benchmarq-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/benchmarq-io/well-known/benchmarq-io-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/benchmarq-io-www-security.txt
- group: auth
  href: https://artifacts.apis.io/benchmarq-io/well-known/benchmarq-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/benchmarq-io-security.txt
- group: agent
  href: https://artifacts.apis.io/benchmarq-io/well-known/benchmarq-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/benchmarq-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/benchmarq-io/hosts/benchmarq-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/benchmarq-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/benchmarq-io/vendors/benchmarq-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/benchmarq-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.benchmarq.io/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://benchmarq.io/en/resources/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://benchmarq.io/en/resources/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://benchmarq.io/resources/getting-started
- group: auth
  href: https://artifacts.apis.io/benchmarq-io/security/benchmarq-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/benchmarq-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/benchmarq-io/security/benchmarq-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/benchmarq-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://benchmarq.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://benchmarq.io/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://benchmarq.io/en/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://benchmarq.io/en/support
- group: operate
  title: ''
  type: Contact
  url: https://benchmarq.io/en/contact
- group: other
  href: https://artifacts.apis.io/benchmarq-io/privacy/benchmarq-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/benchmarq-io-privacy-policy.yml
coverage:
  checked: '2026-11-02'
  detail: Benchmarq's documentation pages are rendered via JavaScript, preventing machine-readable API specifications from being retrieved.
  evidence:
  - status: 200
    url: https://benchmarq.io/en/resources/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-02'
description: Benchmarq provides an AI readiness audit for websites, running over 200 standardized tests to evaluate how well a site can be discovered, read, and trusted by AI search agents. It scores each site from 0 to 100, highlights critical issues, and offers a prioritized fix list. The service includes free plans for developers and supports enterprise features via Enso DX.
image: https://benchmarq.io/og-image.png
layout: provider
modified: '2026-11-02'
name: Benchmarq
nav: Providers
network: true
overview: 'Benchmarq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, SEO, Website Audit, Analytics, and Search.


  Benchmarq''s developer surface includes changelog, documentation, getting-started guide, pricing, support, and 16 more developer resources.'
plans:
- name: Benchmarq Plans Pricing
  plan_count: 3
  slug: benchmarq-io-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 15.1
      score: 21.0
      weight: 0.15
    base: 26.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.19
  coverage:
    artifact_dirs: 21
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.2
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Benchmarq Authentication
  slug: benchmarq-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Benchmarq Domain Security
  slug: benchmarq-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Benchmarq Vulnerability Disclosure
  slug: benchmarq-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: benchmarq-io
tags:
- Artificial Intelligence
- SEO
- Website Audit
- Analytics
- Search
website: https://benchmarq.io/
---
