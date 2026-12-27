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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/keyst-one/changelog/keyst-one-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/keyst-one-changelog.yml
- group: agent
  href: https://artifacts.apis.io/keyst-one/llms/keyst-one-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keyst-one-llms.txt
- group: agent
  href: https://artifacts.apis.io/keyst-one/well-known/keyst-one-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keyst-one-well-known.yml
- group: other
  href: https://artifacts.apis.io/keyst-one/hosts/keyst-one-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keyst-one-hosts.yml
- group: other
  href: https://artifacts.apis.io/keyst-one/vendors/keyst-one-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keyst-one-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keyst.one/terms-of-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.keyst.one/
- group: operate
  title: ''
  type: Roadmap
  url: https://keyst.one/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keyst.one/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KeystoneHQ
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.keyst.one/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.keyst.one/changelog/keystone-changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://support.keyst.one/getting-started/setting-up-keystone-in-5-steps
- group: docs
  title: ''
  type: Documentation
  url: https://dev.keyst.one/
- group: auth
  href: https://artifacts.apis.io/keyst-one/security/keyst-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keyst-one-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keyst.one/
coverage:
  checked: '2026-11-16'
  detail: The provider's website has no public API documentation or machine‑readable spec, only product pages.
  evidence:
  - status: 200
    url: https://keyst.one
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Keystone provides open-source, air‑gapped hardware cryptocurrency wallets and related tools. Their website showcases a range of products such as the Keystone 3 Pro, Keystone Tablet, and accessories, emphasizing security, open‑source firmware, and self‑custody. The company offers detailed guides, a roadmap, and a blog covering crypto‑wallet usage, open‑source development, and partnerships. Keystone positions itself as a secure, community‑focused solution for managing digital assets.
layout: provider
modified: '2026-11-16'
name: Keystone
nav: Providers
network: true
overview: 'Keystone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Hardware Wallet, Open Source, and Security.


  Keystone''s developer surface includes changelog, support, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 14.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 51.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keyst-one/keyst-one-2026-12-08T222700.png
security:
- kind: domain-security
  name: Keystone Domain Security
  slug: keyst-one-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: keyst-one
tags:
- Company
- Cryptocurrency
- Hardware Wallet
- Open Source
- Security
website: https://keyst.one/
---
