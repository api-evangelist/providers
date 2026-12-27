---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 15.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Ethereum Developer Portal & Training offering tools, libraries and documentation for building on Ethereum.
  name: ConsenSys Developer Portal
  slug: consensys-developer-portal
- description: ConsenSys API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: ConsenSys API
  slug: consensys-io-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/consensys-io/plans/consensys-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/consensys-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/consensys-io/rules/consensys-io-rules.yml
  title: ''
  type: Spectral
  url: rules/consensys-io-rules.yml
- group: design
  href: https://artifacts.apis.io/consensys-io/json-ld/consensys-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/consensys-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/consensys-io/vocabulary/consensys-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/consensys-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/consensys-io/data-model/consensys-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/consensys-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://consensys.com/security
- group: design
  href: https://artifacts.apis.io/consensys-io/conformance/consensys-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/consensys-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/consensys-io/llms/consensys-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/consensys-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/consensys-io/well-known/consensys-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/consensys-io-security.txt
- group: agent
  href: https://artifacts.apis.io/consensys-io/well-known/consensys-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/consensys-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/consensys-io/hosts/consensys-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/consensys-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/consensys-io/vendors/consensys-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/consensys-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://consensys.com/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://consensys.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://consensys.com/staking/assets/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://consensys.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://consensys.com/mythx/plans
- group: company
  title: ''
  type: Newsroom
  url: https://consensys.com/media/Jm7Cb3NxPwNqIJBIMTSyD/d17f641d13e6a021cfd2cdc1341d7283/Press_Kit.zip
- group: other
  title: ''
  type: Leadership
  url: https://consensys.com/mythx/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LFDT-Lineth
- group: company
  title: ''
  type: Blog
  url: https://consensys.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://consensys.io/developers/quickstart-and-tutorials
- group: docs
  title: ''
  type: Documentation
  url: https://docs.teku.consensys.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.web3signer.consensys.io/
- group: auth
  href: https://artifacts.apis.io/consensys-io/security/consensys-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/consensys-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/consensys-io/security/consensys-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/consensys-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/consensys-io/security/consensys-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/consensys-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://consensys.com
created: '2026-12-13'
description: Consensys is a global blockchain company focused on building and scaling tools and enterprise software products powered by Ethereum. It develops infrastructure, developer tools, and applications that enable organizations to create, manage, and operate digital asset solutions at scale, supporting both public and private blockchain networks.
image: https://consensys.com/media/0DrHuqKgA1OtJtfz105d39/912f31769d3292794524f0ee50a2d763/homepage-share.jpg
json_schemas:
- name: GetEthV1NodeIdentityResponse
  property_count: 1
  slug: consensys-io-get-eth-v1-node-identity-response
- name: PostEthV1BeaconRewardsAttestationsAttestationidRequest
  property_count: 1
  slug: consensys-io-post-eth-v1-beacon-rewards-attestations-attestationid-request
- name: PostEthV1BeaconRewardsBlocksHeadResponse
  property_count: 3
  slug: consensys-io-post-eth-v1-beacon-rewards-blocks-head-response
- name: PostEthV1BeaconRewardsSyncCommitteeHeadRequest
  property_count: 1
  slug: consensys-io-post-eth-v1-beacon-rewards-sync-committee-head-request
jsonld:
- class_count: 4
  name: Consensys Io Context
  property_count: 4
  slug: consensys-io-context
layout: provider
modified: '2026-12-13'
name: ConsenSys
nav: Providers
network: true
overview: 'ConsenSys is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Infrastructure, Developer Tools, Enterprise, and ConsenSys.


  The ConsenSys catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ConsenSys'' developer surface includes sandbox, pricing, engineering blog, getting-started guide, documentation, and 23 more developer resources.'
plans:
- name: ConsenSys Plans Pricing
  plan_count: 4
  slug: consensys-io-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: ConsenSys API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: consensys-io-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    base: 38.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.62
  coverage:
    artifact_dirs: 18
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 39.5
    discoverability: 78.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ConsenSys Domain Security
  slug: consensys-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ConsenSys Vulnerability Disclosure
  slug: consensys-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ConsenSys Trust Center
  slug: consensys-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: consensys-io
tags:
- Blockchain
- Infrastructure
- Developer Tools
- Enterprise
- ConsenSys
website: https://consensys.com
---
