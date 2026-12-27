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
    cli: three_quarters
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
  score: 4.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/uor-foundation/cli/uor-foundation-cli.yml
  title: ''
  type: CLI
  url: cli/uor-foundation-cli.yml
- group: auth
  href: https://artifacts.apis.io/uor-foundation/security/uor-foundation-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/uor-foundation-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/uor-foundation/llms/uor-foundation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uor-foundation-llms.txt
- group: auth
  href: https://artifacts.apis.io/uor-foundation/well-known/uor-foundation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uor-foundation-security.txt
- group: agent
  href: https://artifacts.apis.io/uor-foundation/well-known/uor-foundation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uor-foundation-well-known.yml
- group: other
  href: https://artifacts.apis.io/uor-foundation/hosts/uor-foundation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uor-foundation-hosts.yml
- group: other
  href: https://artifacts.apis.io/uor-foundation/vendors/uor-foundation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uor-foundation-vendors.yml
- group: build
  href: https://artifacts.apis.io/uor-foundation/packages/uor-foundation-packages.yml
  title: ''
  type: SDKs
  url: packages/uor-foundation-packages.yml
- group: build
  href: https://artifacts.apis.io/uor-foundation/packages/uor-foundation-packages.yml
  title: ''
  type: Packages
  url: packages/uor-foundation-packages.yml
- group: auth
  href: https://artifacts.apis.io/uor-foundation/security/uor-foundation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uor-foundation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/uor-foundation/security/uor-foundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uor-foundation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uor.foundation/
- group: docs
  title: ''
  type: Documentation
  url: https://uor.foundation/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://uor.foundation/docs/reference/cli/
- group: company
  title: ''
  type: Blog
  url: https://uor.foundation/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://uor.foundation/docs/get-started/run/
coverage:
  checked: '2026-11-27'
  detail: Provider documentation lists no machine‑readable OpenAPI spec; attempts to fetch https://uor.foundation/openapi.json returned a retired notice without paths.
  evidence:
  - status: 200
    url: https://uor.foundation/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: UOR Foundation is a 501(c)(3) nonprofit that maintains the Universal Object Reference (UOR) specification, an open standard for content‑addressed decentralized identity of digital objects. It provides open‑source projects, community working groups, and tools for building self‑verifying AI applications. The foundation publishes its specs, governance documents, and blog posts openly, fostering transparent, verifiable development across edge and cloud environments.
image: https://uor.foundation/og-image.png
layout: provider
modified: '2026-11-27'
name: UOR Foundation
nav: Providers
network: true
overview: 'UOR Foundation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Decentralized Identity, Open Standard, SDK, AI Applications, and Non-Profit.


  UOR Foundation''s developer surface includes CLI, documentation, API reference, engineering blog, getting-started guide, and 11 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 17.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.71
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UOR Foundation Domain Security
  slug: uor-foundation-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: UOR Foundation Vulnerability Disclosure
  slug: uor-foundation-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: uor-foundation
tags:
- Decentralized Identity
- Open Standard
- SDK
- AI Applications
- Non-Profit
website: https://uor.foundation/
---
