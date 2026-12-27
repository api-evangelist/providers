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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: SpruceID Agentic Access
  operation_count: 11
  slug: spruceid-agentic-access
  summary_line: 11 operations · 8 acting
api_count: 1
apis:
- description: Sign-In with Ethereum (SIWE) enables Ethereum accounts to authenticate with off-chain services by signing a standardized message format (EIP-4361). SpruceID's SIWE library provides client and server i
  name: SpruceID Sign-In with Ethereum (SIWE) API
  slug: spruceid-sign-in-with-ethereum-siwe-api
- description: 'The SpruceID SSI (Self-Sovereign Identity) core library provides a comprehensive Rust API for signing, issuing, and verifying W3C Verifiable Credentials and JSON Web Tokens. It supports VC Data Model '
  name: SpruceID SSI Core Library API
  slug: spruceid-ssi-core-library-api
- description: 'SpruceID''s OID4VCI (OpenID for Verifiable Credential Issuance) Rust library implements the OpenID4VC credential issuance protocol, enabling credential issuers to deliver W3C Verifiable Credentials to '
  name: SpruceID OID4VCI Credential Issuance API
  slug: spruceid-oid4vci-credential-issuance-api
- description: SpruceID's OID4VP (OpenID for Verifiable Presentations) Rust library implements the OpenID4VC credential presentation protocol, enabling verifier applications to request and receive verifiable credent
  name: SpruceID OID4VP Verifiable Presentations API
  slug: spruceid-oid4vp-verifiable-presentations-api
- description: SpruceID's isomdl library provides a Rust implementation of the ISO/IEC 18013-5 standard for mobile driver's licenses (mDL). It enables issuers to create standards-compliant mDL credentials and verifi
  name: SpruceID isomdl Mobile Driver's License API
  slug: spruceid-isomdl-mobile-drivers-license-api
- baseURL: https://localhost:8080
  baseurl_source: declared
  description: Issue and verify W3C Verifiable Credentials using the VC API specification. Supports both legacy (/issue/credentials, /verify/credentials) and current (/credentials/issue, /credentials/verify) path st
  name: SpruceID Credentials API
  slug: spruceid-credentials-api
- baseURL: https://localhost:8080
  baseurl_source: declared
  description: Health check endpoints
  name: SpruceID Health API
  slug: spruceid-health-api
- baseURL: https://localhost:8080
  baseurl_source: declared
  description: DID resolution implementing the W3C DID Resolution HTTP binding.
  name: SpruceID Identifiers API
  slug: spruceid-identifiers-api
- baseURL: https://localhost:8080
  baseurl_source: declared
  description: Issue and verify W3C Verifiable Presentations. Supports both legacy (/issue/presentations, /verify/presentations) and current (/presentations/issue, /presentations/verify) path styles.
  name: SpruceID Presentations API
  slug: spruceid-presentations-api
- baseURL: https://localhost:8080
  baseurl_source: declared
  description: Bitstring Status List credential endpoint for credential revocation status.
  name: SpruceID Status API
  slug: spruceid-status-api
artifact_total: 18
collections:
- collection_type: open
  name: SpruceID DIDKit HTTP Credentials API
  slug: open-spruceid-credentials-api
- collection_type: open
  name: SpruceID DIDKit HTTP Credentials Health API
  slug: open-spruceid-health-api
- collection_type: open
  name: SpruceID DIDKit HTTP Credentials Identifiers API
  slug: open-spruceid-identifiers-api
- collection_type: open
  name: SpruceID DIDKit HTTP Credentials Presentations API
  slug: open-spruceid-presentations-api
- collection_type: open
  name: SpruceID DIDKit HTTP Credentials Status API
  slug: open-spruceid-status-api
common:
- group: other
  href: https://artifacts.apis.io/spruceid/capabilities/spruceid-capability-edges.yml
  title: SpruceID Business Capability Map
  type: CapabilityMap
  url: capabilities/spruceid-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/spruceid/siwe/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/spruceid/siwe/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/spruceid/siwe/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/spruceid/agentic-access/spruceid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spruceid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spruceid/security/spruceid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spruceid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spruceid.com
- group: other
  title: ''
  type: Developer
  url: https://www.sprucekit.dev/
- group: company
  title: ''
  type: Blog
  url: https://blog.spruceid.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/spruceid
- group: other
  title: ''
  type: KnowledgeBase
  url: https://learn.spruceid.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spruceid.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://spruceid.com/contact
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/spruceid
created: '2026-06-14'
description: SpruceID is a decentralized identity company providing open-source tools and infrastructure for governments and enterprises to issue, verify, and manage digital identity credentials. Their platform supports W3C Verifiable Credentials, Decentralized Identifiers (DIDs), OpenID for Verifiable Credential Issuance (OID4VCI), OpenID for Verifiable Presentations (OID4VP), Sign-In with Ethereum (SIWE), and ISO/IEC 18013-5 mobile driver's licenses (mDL). SpruceID's SpruceKit toolkit enables developers to build wallet apps, credential issuers, and verifier integrations using standards-based identity protocols.
image: https://spruceid.com/favicon.ico
layout: provider
modified: '2026-06-14'
name: SpruceID
nav: Providers
network: true
overview: 'SpruceID publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Credentials API, Health API, Identifiers API, and 7 more. Tagged areas include Decentralized Identity, Verifiable Credentials, DIDs, Sign-In with Ethereum, and Identity Wallet.


  The SpruceID catalog on APIs.io includes 1 Spectral governance ruleset.


  SpruceID''s developer surface includes engineering blog, GitHub presence, and 12 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: SpruceID API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 3
  slug: spruceid-rules
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 13.3
      score: 1.1
      weight: 0.15
    - against: base
      contribution: -0.04
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.84
  coverage:
    artifact_dirs: 17
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 46.5
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 22.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spruceid/spruceid-2026-06-20T194421.png
security:
- kind: domain-security
  name: SpruceID Domain Security
  slug: spruceid-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: spruceid
tags:
- Decentralized Identity
- Verifiable Credentials
- DIDs
- Sign-In with Ethereum
- Identity Wallet
- Government
- OpenID Connect
- W3C Standards
website: https://spruceid.com
---
