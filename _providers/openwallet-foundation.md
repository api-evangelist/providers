---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OpenWallet Foundation Agentic Access
  operation_count: 6
  slug: openwallet-foundation-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: Aries Cloud Agent Python (ACA-Py) exposes an OpenAPI-documented REST Admin API used by controller applications to manage agent behavior, issue and verify credentials, exchange messages, and orchestrat
  name: ACA-Py Admin API
  slug: aca-py-admin-api
- description: Credo (formerly Aries Framework JavaScript) is a TypeScript framework for building decentralized identity and verifiable credential applications. It exposes programmatic interfaces for issuing, verify
  name: Credo API
  slug: credo-api
- description: Askar is a secure storage backend for digital wallets that manages cryptographic keys, secrets, and credential records. It provides language bindings (Python, Rust, JavaScript, Kotlin, Swift) for read
  name: Askar API
  slug: askar-api
- description: VC API is an implementation of the W3C Verifiable Credentials API draft standard, exposing REST endpoints for verifiable credential issuance, verification, and presentation exchange.
  name: VC API
  slug: vc-api
- description: OpenWallet Foundation maintains Selective Disclosure for JSON Web Tokens (SD-JWT) libraries across multiple languages including JavaScript, Python, Rust, Kotlin, and .NET. These libraries expose progr
  name: SD-JWT Libraries
  slug: sd-jwt-api
- baseURL_template: http://{host}:{port}
  baseurl_source: spec_template
  description: The Basicmessages API from OpenWallet Foundation — 1 operation(s) for basicmessages.
  name: OpenWallet Foundation Basicmessages API
  slug: openwallet-foundation-basicmessages-api
- baseURL_template: http://{host}:{port}
  baseurl_source: spec_template
  description: The Connections API from OpenWallet Foundation — 1 operation(s) for connections.
  name: OpenWallet Foundation Connections API
  slug: openwallet-foundation-connections-api
- baseURL_template: http://{host}:{port}
  baseurl_source: spec_template
  description: The Forward API from OpenWallet Foundation — 1 operation(s) for forward.
  name: OpenWallet Foundation Forward API
  slug: openwallet-foundation-forward-api
- baseURL_template: http://{host}:{port}
  baseurl_source: spec_template
  description: The Issue Credential API from OpenWallet Foundation — 1 operation(s) for issue credential.
  name: OpenWallet Foundation Issue Credential API
  slug: openwallet-foundation-issue-credential-api
- baseURL_template: http://{host}:{port}
  baseurl_source: spec_template
  description: The Present Proof API from OpenWallet Foundation — 1 operation(s) for present proof.
  name: OpenWallet Foundation Present Proof API
  slug: openwallet-foundation-present-proof-api
- baseURL_template: http://{host}:{port}
  baseurl_source: spec_template
  description: The Ws API from OpenWallet Foundation — 1 operation(s) for ws.
  name: OpenWallet Foundation Ws API
  slug: openwallet-foundation-ws-api
artifact_total: 25
collections:
- collection_type: open
  name: ACA-Py Admin Basicmessages API
  slug: open-openwallet-foundation-basicmessages-api
- collection_type: open
  name: ACA-Py Admin Basicmessages Connections API
  slug: open-openwallet-foundation-connections-api
- collection_type: open
  name: ACA-Py Admin Basicmessages Forward API
  slug: open-openwallet-foundation-forward-api
- collection_type: open
  name: ACA-Py Admin Basicmessages Issue Credential API
  slug: open-openwallet-foundation-issue-credential-api
- collection_type: open
  name: ACA-Py Admin Basicmessages Present Proof API
  slug: open-openwallet-foundation-present-proof-api
- collection_type: open
  name: ACA-Py Admin Basicmessages Ws API
  slug: open-openwallet-foundation-ws-api
- collection_type: open
  name: ACA-Py Admin API
  slug: open-openwallet-foundation
common:
- group: other
  href: https://artifacts.apis.io/openwallet-foundation/capabilities/openwallet-foundation-capability-edges.yml
  title: OpenWallet Foundation Business Capability Map
  type: CapabilityMap
  url: capabilities/openwallet-foundation-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/openwallet-foundation/plans/openwallet-foundation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openwallet-foundation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openwallet-foundation/rate-limits/openwallet-foundation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openwallet-foundation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openwallet-foundation/finops/openwallet-foundation-finops.yml
  title: ''
  type: FinOps
  url: finops/openwallet-foundation-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/openwallet-foundation/acapy/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/openwallet-foundation/acapy/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/openwallet-foundation/acapy/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/openwallet-foundation/acapy/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/openwallet-foundation/acapy/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/openwallet-foundation/acapy/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/openwallet-foundation/agentic-access/openwallet-foundation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openwallet-foundation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openwallet-foundation/security/openwallet-foundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openwallet-foundation-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openwallet-foundation/authentication/openwallet-foundation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openwallet-foundation-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/open-wallet-foundation
- group: company
  title: OpenWallet Foundation
  type: Website
  url: https://openwallet.foundation/
- group: docs
  title: Projects
  type: Documentation
  url: https://openwallet.foundation/projects/
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/openwallet-foundation
- group: build
  title: GitHub Labs
  type: GitHubOrganization
  url: https://github.com/openwallet-foundation-labs
- group: company
  title: Blog
  type: Blog
  url: https://openwallet.foundation/blog/
- group: operate
  title: Community
  type: Community
  url: https://openwallet.foundation/community/
- group: other
  title: Mailing Lists
  type: Mailing List
  url: https://lists.openwallet.foundation/
- group: company
  title: About
  type: About
  url: https://openwallet.foundation/about/
- group: commercial
  title: Privacy
  type: Privacy
  url: https://openwallet.foundation/privacy-policy/
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://openwallet.foundation/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/openwallet-foundation/terms/openwallet-foundation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openwallet-foundation-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/openwallet-foundation/data-license/openwallet-foundation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openwallet-foundation-data-license.yml
created: '2026-03-16'
description: The OpenWallet Foundation is a Linux Foundation Europe project that brings developers and standards organizations together to facilitate global interoperability of verifiable credentials and digital wallet technology. It develops open source engines for secure, privacy-preserving digital identity solutions.
finops:
- has_sources: false
  method: generated
  name: OpenWallet Foundation Finops
  primary_unit: request
  service_category: API
  slug: openwallet-foundation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openwallet-foundation.png
layout: provider
modified: '2026-04-28'
name: OpenWallet Foundation
nav: Providers
network: true
overview: 'OpenWallet Foundation publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Basicmessages API, Connections API, Forward API, and 8 more. Tagged areas include Credentials, Digital Wallet, Identity, and Linux Foundation.


  The OpenWallet Foundation catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenWallet Foundation''s developer surface includes authentication, documentation, engineering blog, privacy policy, and 22 more developer resources.'
plans:
- name: OpenWallet Foundation Plans Pricing
  plan_count: 3
  slug: openwallet-foundation-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: OpenWallet Foundation Rate Limits
  slug: openwallet-foundation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: OpenWallet Foundation API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: openwallet-foundation-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 19.5
      score: 19.0
      weight: 0.15
    - against: base
      contribution: 6.24
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 37.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.77
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 51.4
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/openwallet-foundation/openwallet-foundation-2026-06-20T191051.png
security:
- kind: authentication
  name: OpenWallet Foundation Authentication
  slug: openwallet-foundation-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpenWallet Foundation Domain Security
  slug: openwallet-foundation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openwallet-foundation
tags:
- Credentials
- Digital Wallet
- Identity
- Linux Foundation
website: https://openwallet.foundation/
---
