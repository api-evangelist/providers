---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: bearer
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Parcel is Oasis Labs' data-governance API for uploading and tokenizing sensitive data, defining programmable access grants and permissions, running confidential compute jobs over that data, and managi
  name: Oasis Labs Parcel API
  slug: oasis-labs-parcel-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/oasis-labs/mcp/oasis-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/oasis-labs-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.oasislabs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.oasislabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oasislabs.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oasislabs.com/parcel/latest/parcel-api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oasislabs.com/parcel/latest
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oasislabs
- group: company
  title: ''
  type: Blog
  url: https://medium.com/oasislabs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oasislabs.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oasislabs.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/oasis-labs/packages/oasis-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/oasis-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/oasis-labs/packages/oasis-labs-packages.yml
  title: ''
  type: Packages
  url: packages/oasis-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/oasis-labs/cli/oasis-labs-cli.yml
  title: ''
  type: CLI
  url: cli/oasis-labs-cli.yml
- group: auth
  href: https://artifacts.apis.io/oasis-labs/authentication/oasis-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oasis-labs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oasis-labs/scopes/oasis-labs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/oasis-labs-scopes.yml
- group: design
  href: https://artifacts.apis.io/oasis-labs/conventions/oasis-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oasis-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/oasis-labs/lifecycle/oasis-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oasis-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oasis-labs/conformance/oasis-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oasis-labs-conformance.yml
- group: auth
  href: https://artifacts.apis.io/oasis-labs/security/oasis-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oasis-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/oasis-labs/llms/oasis-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oasis-labs-llms.txt
created: '2026-07-17'
description: Oasis Labs builds privacy-preserving data and compute technologies. Its developer platform, Parcel, is a data-governance API for uploading, tokenizing, and computing over sensitive datasets under programmable access grants, with confidential compute jobs and identity/permission management. Oasis Labs also ships PrivateSQL (differential-privacy SQL analytics) and privacy-preserving AI tooling built on secure enclaves, MPC, homomorphic encryption, and zero-knowledge proofs. The company was founded out of UC Berkeley and is backed by a16z, DCVC, Pantera Capital, and Polychain. The Parcel REST API is documented at docs.oasislabs.com with an official TypeScript SDK and OAuth2 client-credentials (private_key_jwt) authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oasis-labs.png
layout: provider
modified: '2026-07-20'
name: Oasis Labs
nav: Providers
network: true
overview: 'Oasis Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Privacy, Data Governance, Confidential Computing, and Blockchain.


  Oasis Labs'' developer surface includes documentation, API reference, getting-started guide, engineering blog, CLI, authentication, and 14 more developer resources.'
random_paper: 6
scopes:
- name: Oasis Labs Scopes
  scope_count: 7
  slug: oasis-labs-scopes
  summary_line: 7 scopes
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 21.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.81
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 21.8
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oasis-labs/oasis-labs-2026-08-07T185904.png
security:
- kind: authentication
  name: Oasis Labs Authentication
  slug: oasis-labs-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Oasis Labs Domain Security
  slug: oasis-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oasis-labs
tags:
- Company
- Privacy
- Data Governance
- Confidential Computing
- Blockchain
- Differential Privacy
- Machine Learning
- Developer Platform
- Web3
website: https://www.oasislabs.com/
---
