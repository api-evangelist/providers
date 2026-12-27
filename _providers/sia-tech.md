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
    cli: quarter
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/sia-tech/well-known/sia-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sia-tech-well-known.yml
- group: build
  href: https://artifacts.apis.io/sia-tech/cli/sia-tech-cli.yml
  title: ''
  type: CLI
  url: cli/sia-tech-cli.yml
- group: agent
  href: https://artifacts.apis.io/sia-tech/llms/sia-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sia-tech-llms.txt
- group: other
  href: https://artifacts.apis.io/sia-tech/hosts/sia-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sia-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/sia-tech/vendors/sia-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sia-tech-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sia.tech/
- group: auth
  href: https://artifacts.apis.io/sia-tech/security/sia-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sia-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sia.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devs.sia.storage/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sia.tech/
- group: docs
  title: ''
  type: APIReference
  url: https://devs.sia.storage/docs/quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://devs.sia.storage/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://sia.tech/support
- group: company
  title: ''
  type: Blog
  url: https://sia.tech/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/siafoundation
- group: operate
  title: ''
  type: Roadmap
  url: https://sia.tech/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://sia.tech/store-your-data
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sia.tech/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sia.tech/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/sia-tech/terms/sia-tech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sia-tech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sia-tech/privacy/sia-tech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sia-tech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sia-tech/eligibility/sia-tech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sia-tech-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sia-tech/ai-preferences/sia-tech-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sia-tech-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sia-tech/data-license/sia-tech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sia-tech-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Docs site renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.sia.tech/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: Sia provides decentralized cloud storage built on a blockchain-based network, enabling developers to encrypt, encode, distribute, and retrieve data securely across independent storage providers. The platform offers 50 GB of free storage, SDKs for multiple languages, and a suite of tools for building resilient, privacy‑preserving applications. Sia’s open network ensures users retain control of encryption keys while leveraging global redundancy and cryptographic proofs for data integrity.
image: https://sia.tech/og/index.png
layout: provider
modified: '2026-10-28'
name: Sia
nav: Providers
network: true
overview: 'Sia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Decentralized Storage, Cloud Storage, Blockchain, and Open Source.


  Sia''s developer surface includes CLI, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 17 more developer resources.'
random_paper: 22
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 27.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.59
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sia-tech/sia-tech-2026-11-03T143148.png
security:
- kind: domain-security
  name: Sia Domain Security
  slug: sia-tech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sia-tech
tags:
- Company
- Decentralized Storage
- Cloud Storage
- Blockchain
- Open Source
- Developer Tools
website: https://sia.tech/
---
