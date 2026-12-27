---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 7.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.certora.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.certora.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.certora.com/en/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.certora.com/en/latest/docs/prover/cli/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.certora.com/en/latest/docs/user-guide/install.html
- group: company
  title: ''
  type: Blog
  url: https://www.certora.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.certora.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://prover.certora.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.certora.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.certora.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Certora
- group: build
  href: https://artifacts.apis.io/certora/packages/certora-packages.yml
  title: ''
  type: Packages
  url: packages/certora-packages.yml
- group: build
  href: https://artifacts.apis.io/certora/packages/certora-packages.yml
  title: ''
  type: SDKs
  url: packages/certora-packages.yml
- group: build
  href: https://artifacts.apis.io/certora/cli/certora-cli.yml
  title: ''
  type: CLI
  url: cli/certora-cli.yml
- group: operate
  href: https://artifacts.apis.io/certora/changelog/certora-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/certora-changelog.yml
- group: auth
  href: https://artifacts.apis.io/certora/authentication/certora-authentication.yml
  title: ''
  type: Authentication
  url: authentication/certora-authentication.yml
- group: design
  href: https://artifacts.apis.io/certora/lifecycle/certora-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/certora-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/certora/llms/certora-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/certora-llms.txt
- group: auth
  href: https://artifacts.apis.io/certora/security/certora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/certora-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/certora/terms/certora-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/certora-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/certora/privacy/certora-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/certora-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/certora/eligibility/certora-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/certora-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/certora/data-license/certora-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/certora-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/certora/autoprover-skill
created: '2026-07-17'
description: Certora is a smart-contract security company whose core product is the Certora Prover, a state-of-the-art automated formal-verification engine that checks every possible contract state and execution path to find critical vulnerabilities in smart contracts running on EVM-based chains, Solana, Stellar (Soroban), and Sui. Developers write rules in the Certora Verification Language (CVL) and submit verification jobs to Certora's cloud from the command line using the open-source certora-cli (certoraRun) tool, which authenticates with a personal access key. Alongside the Prover, Certora offers the Gambit mutation-testing tool, expert manual audits, and verification contests, and reports protecting over $100B in total value locked across major DeFi protocols. This profile was surfaced as an Electric Capital portfolio company and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/certora.png
layout: provider
modified: '2026-07-18'
name: Certora
nav: Providers
network: true
overview: 'Certora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Formal Verification, Smart Contracts, and Blockchain.


  Certora''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, CLI, and 17 more developer resources.'
random_paper: 32
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 32.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.04
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 73.7
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 33.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/certora/certora-2026-07-25T205007.png
security:
- kind: authentication
  name: Certora Authentication
  slug: certora-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Certora Domain Security
  slug: certora-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: certora
tags:
- Company
- Security
- Formal Verification
- Smart Contracts
- Blockchain
- Developer Tools
- CLI
- Web3
website: https://www.certora.com/
---
