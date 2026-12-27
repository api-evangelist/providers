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
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/delvtech/elf-contracts/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/delvtech/elf-contracts/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/delvtech/elf-contracts/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/delvtech/elf-contracts/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/element/security/element-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/element-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://element.fi
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.element.fi
- group: docs
  title: ''
  type: Documentation
  url: https://docs.element.fi
- group: docs
  title: Element Protocol Smart Contracts
  type: APIReference
  url: https://docs-delv.gitbook.io/element-protocol-developer-docs/element/element-smart-contracts.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs-delv.gitbook.io/element-protocol-developer-docs/getting-started/buying-fixed-rates.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/element-fi
- group: build
  title: elf-contracts (core protocol)
  type: SourceCode
  url: https://github.com/delvtech/elf-contracts
- group: operate
  title: Public Releases
  type: ChangeLog
  url: https://docs-delv.gitbook.io/element-protocol-developer-docs/developers/public-releases.md
- group: auth
  title: Element Protocol Security & Audits
  type: Security
  url: https://docs-delv.gitbook.io/element-protocol-developer-docs/developers/security.md
- group: build
  href: https://artifacts.apis.io/element/packages/element-packages.yml
  title: ''
  type: Packages
  url: packages/element-packages.yml
- group: build
  href: https://artifacts.apis.io/element/packages/element-packages.yml
  title: elf-sdk (TypeScript)
  type: SDKs
  url: packages/element-packages.yml
- group: agent
  href: https://artifacts.apis.io/element/llms/element-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/element-llms.txt
- group: agent
  href: https://artifacts.apis.io/element/well-known/element-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/element-well-known.yml
created: '2026-07-17'
description: 'Element (Element Finance) is an Andreessen Horowitz-backed decentralized finance protocol for fixed and variable yield on crypto assets. The protocol splits an interest-bearing position into tradable Principal Tokens (PTs) and Yield Tokens (YTs) so users can lock in a fixed rate by buying discounted principal, or take variable-rate exposure, redeeming at face value on maturity via on-chain AMMs. It also ships the Council governance framework (voting vaults, delegation, the Governance Steering Council) that powers the Element DAO. Element is a smart-contract protocol on Ethereum rather than a hosted REST API: developers integrate through the on-chain contracts, the elf-sdk TypeScript library, and the published contract reference. The team has since rebranded to DELV (delvtech).'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/element.png
layout: provider
modified: '2026-07-19'
name: Element
nav: Providers
network: true
overview: 'Element is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Decentralized Finance, Fixed Income, and Yield.


  Element''s developer surface includes documentation, API reference, getting-started guide, changelog, and 14 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: base
      contribution: 3.19
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 18.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 50.0
  previous_composite: 20.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/element/element-2026-07-25T213117.png
security:
- kind: domain-security
  name: Element Domain Security
  slug: element-domain-security
  summary_line: DNSSEC
slug: element
tags:
- Company
- DeFi
- Decentralized Finance
- Fixed Income
- Yield
- Ethereum
- Smart Contracts
- Cryptocurrency
- Governance
- DAO
website: https://element.fi
---
