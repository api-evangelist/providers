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
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: bearer
    cli: quarter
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 19.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Helium Network API providing endpoints for network management, device provisioning, and analytics.
  name: Helium API
  slug: helium-api
- description: Helium Network API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-03); not the provider's own document.
  name: Helium Network API
  slug: helium-inc-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/helium-inc/rules/helium-inc-rules.yml
  title: ''
  type: Spectral
  url: rules/helium-inc-rules.yml
- group: design
  href: https://artifacts.apis.io/helium-inc/json-ld/helium-inc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/helium-inc-context.jsonld
- group: design
  href: https://artifacts.apis.io/helium-inc/vocabulary/helium-inc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/helium-inc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/helium-inc/data-model/helium-inc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/helium-inc-data-model.yml
- group: build
  href: https://artifacts.apis.io/helium-inc/cli/helium-inc-cli.yml
  title: ''
  type: CLI
  url: cli/helium-inc-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: auth
  href: https://artifacts.apis.io/helium-inc/authentication/helium-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/helium-inc-authentication.yml
- group: design
  href: https://artifacts.apis.io/helium-inc/conformance/helium-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helium-inc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/helium-inc/llms/helium-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helium-inc-llms.txt
- group: agent
  href: https://artifacts.apis.io/helium-inc/well-known/helium-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helium-inc-well-known.yml
- group: other
  href: https://artifacts.apis.io/helium-inc/hosts/helium-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helium-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/helium-inc/vendors/helium-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helium-inc-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.helium.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.helium.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/helium
- group: company
  title: ''
  type: Blog
  url: https://www.helium.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.helium.com/iot/onboard-a-hotspot/on-device
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.helium.com/
- group: auth
  href: https://artifacts.apis.io/helium-inc/security/helium-inc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/helium-inc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/helium-inc/security/helium-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helium-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.helium.com/
coverage:
  checked: '2026-12-03'
  detail: Documentation is publicly available but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.helium.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Helium Network provides carrier‑grade Wi‑Fi offload infrastructure, turnkey Passpoint integration, real‑time quality metrics, and network enablement for mobile operators and enterprises. The company builds a platform that aggregates and monetizes wireless connectivity, offering APIs for network management, device provisioning, and analytics.
image: https://framerusercontent.com/images/SDT37tqjOBC0xGG4oRqgmyBTeM.png
json_schemas:
- name: GetEcccompactResponse
  property_count: 10
  slug: helium-inc-get-ecccompact-response
- name: GetV1KeytoassetkeyResponse
  property_count: 10
  slug: helium-inc-get-v1-keytoassetkey-response
- name: GetV2HotspotKeytoassetkeyResponse
  property_count: 10
  slug: helium-inc-get-v2-hotspot-keytoassetkey-response
- name: GetV2HotspotsResponse
  property_count: 2
  slug: helium-inc-get-v2-hotspots-response
- name: GetV2OuiIdResponse
  property_count: 6
  slug: helium-inc-get-v2-oui-id-response
- name: GetV2WalletWalletpublickeyResponse
  property_count: 3
  slug: helium-inc-get-v2-wallet-walletpublickey-response
jsonld:
- class_count: 7
  name: Helium Inc Context
  property_count: 24
  slug: helium-inc-context
layout: provider
modified: '2026-12-03'
name: Helium Network
nav: Providers
network: true
overview: 'Helium Network is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Wi-Fi, Networks, Carrier, Connectivity, and Platform.


  The Helium Network catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Helium Network''s developer surface includes CLI, authentication, engineering blog, getting-started guide, and 17 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Helium Network API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: helium-inc-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 20.4
      score: 23.3
      weight: 0.15
    base: 30.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.76
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 28.0
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helium-inc/helium-inc-2026-12-08T214230.png
security:
- kind: authentication
  name: Helium Network Authentication
  slug: helium-inc-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Helium Network Domain Security
  slug: helium-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Helium Network Vulnerability Disclosure
  slug: helium-inc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: helium-inc
tags:
- Wi-Fi
- Networks
- Carrier
- Connectivity
- Platform
website: https://www.helium.com/
---
