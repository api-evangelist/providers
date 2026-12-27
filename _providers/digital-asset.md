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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
api_count: 6
apis:
- baseURL: https://api.utilities.digitalasset.com
  baseurl_source: declared
  description: The common API from Digital Asset — 3 operation(s) for common.
  name: Digital Asset Common API
  phrasing_intents:
  - id: root
    intent: Get the API root
    question: What does the root of the API return?
  - id: isReady
    intent: Check readiness
    question: Is the API ready to serve requests?
  - id: isLive
    intent: Check live status
    question: Is the API live?
  phrasing_ops: 3
  slug: digital-asset-common-api
- baseURL: https://api.utilities.digitalasset.com
  baseurl_source: declared
  description: The operator API from Digital Asset — 5 operation(s) for operator.
  name: Digital Asset Operator API
  phrasing_intents:
  - id: getOpenApiSpec
    intent: Get the API specification
    question: Where can I download the OpenAPI spec for the utilities API?
  - id: getOperator
    intent: Get the operator details
    question: Who is the operator behind the utilities API?
  - id: getAllPackages
    intent: List all packages
    question: Which packages are available in the utilities app?
  - id: getAllInstrumentConfigurations
    intent: List all instrument configurations
    question: What instrument configurations exist in the utilities app?
  - id: getInstrumentConfiguration
    intent: Get an instrument configuration
    question: What is the configuration of a specific instrument?
  phrasing_ops: 5
  slug: digital-asset-operator-api
- baseURL: https://api.utilities.digitalasset.com
  baseurl_source: declared
  description: The public API from Digital Asset — 11 operation(s) for public.
  name: Digital Asset Public API
  phrasing_intents:
  - id: getAllocationFactory
    intent: Get the allocation factory for a registrar
    question: How do I get the factory and choice context for creating allocations on a registrar?
  - id: getAllocationTransferContext
    intent: Get the transfer context for an allocation
    question: How do I get the choice context to transfer tokens from an allocation?
  - id: getAllocationWithdrawContext
    intent: Get the withdraw context for an allocation
    question: How do I get the choice context to withdraw an allocation?
  - id: getAllocationCancelContext
    intent: Get the cancel context for an allocation
    question: How do I get the choice context to cancel an allocation?
  - id: getRegistryInfo
    intent: Get information about a registrar's registry
    question: Which standards does a registrar's registry support?
  - id: listInstruments
    intent: List instruments managed by a registrar
    question: What instruments does a registrar manage?
  - id: getInstrument
    intent: Get an instrument's metadata
    question: What metadata is stored for a token instrument?
  - id: getTransferFactory
    intent: Get the direct transfer factory for a registrar
    question: How do I get the factory and choice context for a direct transfer?
  phrasing_ops: 11
  slug: digital-asset-public-api
- baseURL: https://api.utilities.digitalasset.com
  baseurl_source: declared
  description: The registry API from Digital Asset — 18 operation(s) for registry.
  name: Digital Asset Registry API
  phrasing_intents:
  - id: getMintOfferCreateContext
    intent: Get mint offer creation context
    question: How do I get the factory and choice context needed to create a mint offer?
  - id: getMintRequestCreateContext
    intent: Get mint request creation context
    question: Can I get the context for a mint request before creating it?
  - id: getBurnOfferCreateContext
    intent: Get burn offer creation context
    question: How do I get the context for a burn offer?
  - id: getBurnRequestCreateContext
    intent: Get burn request creation context
    question: Can I get the context for a burn request before creating it?
  - id: getMintOfferAcceptContext
    intent: Accept a mint offer
    question: How do I accept a mint offer I received?
  - id: getMintOfferRejectContext
    intent: Reject a mint offer
    question: Can I reject a mint offer I received?
  - id: getMintOfferCancelContext
    intent: Cancel a mint offer
    question: Can I cancel a mint offer before it is accepted?
  - id: getMintRequestAcceptContext
    intent: Accept a mint request
    question: How do I accept a mint request?
  phrasing_ops: 18
  slug: digital-asset-registry-api
artifact_total: 14
collections:
- collection_type: open
  name: Utilities Common API
  slug: open-digital-asset-common-api
- collection_type: open
  name: Digital Asset Operator API
  slug: open-digital-asset-operator-api
- collection_type: open
  name: Digital Asset Public API
  slug: open-digital-asset-public-api
- collection_type: open
  name: Digital Asset Registry API
  slug: open-digital-asset-registry-api
common:
- group: other
  href: https://artifacts.apis.io/digital-asset/capabilities/digital-asset-capability-edges.yml
  title: Digital Asset Business Capability Map
  type: CapabilityMap
  url: capabilities/digital-asset-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.digitalasset.com/blog/rss.xml
- group: agent
  href: https://artifacts.apis.io/digital-asset/mcp/digital-asset-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/digital-asset-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.digitalasset.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.digitalasset.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.digitalasset.com/registry/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.digitalasset.com/api-reference/operator/get-apiutilitiesv0operator
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.digitalasset.com/registry/get-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.digitalasset.com/registry/support/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.digitalasset.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.digitalasset.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/digital-asset
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digitalasset.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.digitalasset.com/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://www.digitalasset.com/trust-center
- group: auth
  title: ''
  type: Security
  url: https://www.digitalasset.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/digital-asset/security/digital-asset-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/digital-asset-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/digital-asset/security/digital-asset-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digital-asset-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/digital-asset/authentication/digital-asset-authentication.yml
  title: ''
  type: Authentication
  url: authentication/digital-asset-authentication.yml
- group: other
  href: https://artifacts.apis.io/digital-asset/a2a/digital-asset-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/digital-asset-a2a.yml
- group: agent
  href: https://artifacts.apis.io/digital-asset/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/digital-asset/llms/digital-asset-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digital-asset-llms.txt
- group: agent
  href: https://artifacts.apis.io/digital-asset/well-known/digital-asset-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/digital-asset-well-known.yml
- group: build
  href: https://artifacts.apis.io/digital-asset/packages/digital-asset-packages.yml
  title: ''
  type: Packages
  url: packages/digital-asset-packages.yml
- group: build
  href: https://artifacts.apis.io/digital-asset/packages/digital-asset-packages.yml
  title: ''
  type: SDKs
  url: packages/digital-asset-packages.yml
- group: design
  href: https://artifacts.apis.io/digital-asset/conformance/digital-asset-conformance.yml
  title: ''
  type: Conformance
  url: conformance/digital-asset-conformance.yml
- group: design
  href: https://artifacts.apis.io/digital-asset/errors/digital-asset-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/digital-asset-problem-types.yml
- group: design
  href: https://artifacts.apis.io/digital-asset/lifecycle/digital-asset-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/digital-asset-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.digitalasset.com/registry/releases/versioning
- group: operate
  href: https://artifacts.apis.io/digital-asset/changelog/digital-asset-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/digital-asset-changelog.yml
- group: design
  href: https://artifacts.apis.io/digital-asset/conventions/digital-asset-conventions.yml
  title: ''
  type: Conventions
  url: conventions/digital-asset-conventions.yml
- group: design
  href: https://artifacts.apis.io/digital-asset/data-model/digital-asset-data-model.yml
  title: ''
  type: DataModel
  url: data-model/digital-asset-data-model.yml
- group: start
  href: https://artifacts.apis.io/digital-asset/sandbox/digital-asset-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/digital-asset-sandbox.yml
- group: build
  href: https://artifacts.apis.io/digital-asset/cli/digital-asset-cli.yml
  title: ''
  type: CLI
  url: cli/digital-asset-cli.yml
- group: other
  href: https://artifacts.apis.io/digital-asset/overlays/digital-asset-utilities-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/digital-asset-utilities-overlay.yaml
- group: other
  href: https://artifacts.apis.io/digital-asset/privacy/digital-asset-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/digital-asset-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/digital-asset/deprecation/digital-asset-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/digital-asset-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/digital-asset/compliance/digital-asset-compliance.yml
  title: ''
  type: Attestations
  url: compliance/digital-asset-compliance.yml
created: '2026-08-04'
description: 'Digital Asset is the company behind Canton, a privacy-enabled public blockchain built for regulated institutional finance, and Daml, the smart-contract language that runs on it. Its commercial products sit on top of the Canton Network: the DA Registry, a production platform for issuing, minting, burning, transferring and redeeming institutional-grade tokenized assets with credential-based allowlists, blocklists and proof-of-transfer; xReserve, which brings Circle''s USDC onto Canton; and a Covalidation Service for operating validator infrastructure. Its public developer surface is the Utilities (Operator Backend) API plus four Canton Token Standard (CIP-56) off-ledger APIs — token metadata, transfer instruction, allocation and allocation instruction — all published as OpenAPI 3.0 and served across MainNet, TestNet and DevNet environments. Digital Asset also publishes an A2A agent card and a packaged Agent Skill for its Registry workflows.'
image: https://www.digitalasset.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Digital Asset
nav: Providers
network: true
overview: 'Digital Asset publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Common API, Operator API, Public API, and 1 more. Tagged areas include Blockchain, Tokenization, Digital Assets, Financial Services, and Distributed Ledger.


  The Digital Asset catalog on APIs.io includes 1 Spectral governance ruleset.


  Digital Asset''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 31 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Digital Asset API Rules
  rule_count: 48
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 10
  slug: digital-asset-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.47
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 48.1
    developer_ergonomics: 86.0
    discoverability: 78.6
    operational_transparency: 40.5
  previous_composite: 52.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 4
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/digital-asset/digital-asset-2026-08-07T164342.png
security:
- kind: authentication
  name: Digital Asset Authentication
  slug: digital-asset-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Digital Asset Domain Security
  slug: digital-asset-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Digital Asset Vulnerability Disclosure
  slug: digital-asset-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Digital Asset Trust Center
  slug: digital-asset-trust-center
  summary_line: ISO/IEC 27001, SOC 2 Type II, Cloud Security Alliance STAR (Level 1, CAIQ v4.0.2), CIS SecureSuite Member
skill_count: 1
skills:
- name: Digitalasset
  slug: digital-asset-registry
  url: https://artifacts.apis.io/digital-asset/skills/digital-asset-registry.md
slug: digital-asset
tags:
- Blockchain
- Tokenization
- Digital Assets
- Financial Services
- Distributed Ledger
- Smart Contracts
- Capital Markets
- Canton Network
- Daml
- Stablecoins
- A2A
website: https://www.digitalasset.com/
---
