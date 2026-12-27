---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.kerne.fi
  baseurl_source: declared
  description: 'Kerne API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Kerne API
  slug: kerne-fi-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/kerne-fi/capabilities/kerne-fi-capability-edges.yml
  title: Kerne Business Capability Map
  type: CapabilityMap
  url: capabilities/kerne-fi-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/kerne-fi/plans/kerne-fi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kerne-fi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kerne-fi/rules/kerne-fi-rules.yml
  title: ''
  type: Spectral
  url: rules/kerne-fi-rules.yml
- group: design
  href: https://artifacts.apis.io/kerne-fi/json-ld/kerne-fi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kerne-fi-context.jsonld
- group: design
  href: https://artifacts.apis.io/kerne-fi/vocabulary/kerne-fi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kerne-fi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kerne-fi/data-model/kerne-fi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kerne-fi-data-model.yml
- group: design
  href: https://artifacts.apis.io/kerne-fi/conformance/kerne-fi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kerne-fi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kerne-fi/llms/kerne-fi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kerne-fi-llms.txt
- group: auth
  href: https://artifacts.apis.io/kerne-fi/well-known/kerne-fi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kerne-fi-security.txt
- group: agent
  href: https://artifacts.apis.io/kerne-fi/well-known/kerne-fi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kerne-fi-well-known.yml
- group: other
  href: https://artifacts.apis.io/kerne-fi/hosts/kerne-fi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kerne-fi-hosts.yml
- group: other
  href: https://artifacts.apis.io/kerne-fi/vendors/kerne-fi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kerne-fi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kerne.fi/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://kerne.fi/status
- group: auth
  title: ''
  type: Security
  url: https://kerne.fi/security/audits
- group: operate
  title: ''
  type: Roadmap
  url: https://kerne.fi/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kerne.fi/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://kerne.fi/pricing
- group: other
  title: ''
  type: Leadership
  url: https://kerne.fi/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kerne-protocol
- group: docs
  title: ''
  type: Documentation
  url: https://kerne.fi/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://kerne.fi/docs/getting-started-using-kerne
- group: auth
  href: https://artifacts.apis.io/kerne-fi/security/kerne-fi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kerne-fi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kerne-fi/security/kerne-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kerne-fi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kerne.fi/
coverage:
  checked: '2026-11-13'
  detail: The provider's documentation is public HTML but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found.
  evidence:
  - status: 200
    url: https://kerne.fi/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kerne is a delta‑neutral stablecoin protocol on Base, offering the kUSD token backed 1:1 by USDC. The platform provides on‑chain redemption, transparent reserves, and a suite of tools including a terminal, minting interface, and detailed risk and audit documentation. It emphasizes honesty through public audits, proof‑of‑reserves, and a transparency hub, aiming to give users stable digital dollars that remain under their own wallet control.
json_schemas:
- name: GetApiForecastResponse
  property_count: 5
  slug: kerne-fi-get-api-forecast-response
- name: PostInfoRequest
  property_count: 2
  slug: kerne-fi-post-info-request
jsonld:
- class_count: 2
  name: Kerne Fi Context
  property_count: 7
  slug: kerne-fi-context
layout: provider
modified: '2026-11-13'
name: Kerne
nav: Providers
network: true
overview: 'Kerne is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Stablecoins, Cryptocurrency, Finance, and Base.


  The Kerne catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kerne''s developer surface includes pricing, documentation, getting-started guide, and 22 more developer resources.'
plans:
- name: Kerne Plans Pricing
  plan_count: 1
  slug: kerne-fi-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Kerne API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: kerne-fi-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 33.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 8.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 20.9
    discoverability: 82.1
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kerne-fi/kerne-fi-2026-12-08T222633.png
security:
- kind: domain-security
  name: Kerne Domain Security
  slug: kerne-fi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kerne Vulnerability Disclosure
  slug: kerne-fi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kerne-fi
tags:
- Company
- Stablecoins
- Cryptocurrency
- Finance
- Base
- Protocol
website: https://kerne.fi/
---
