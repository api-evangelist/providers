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
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Zendure Agentic Access
  operation_count: 4
  slug: zendure-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: http://<server-ip>
  baseurl_source: spec
  description: The Properties API from Zendure, for properties.
  name: Zendure Properties API
  slug: zendure-properties-api
- baseURL: http://<server-ip>
  baseurl_source: spec
  description: The Rpc API from Zendure, for rpc.
  name: Zendure Rpc API
  slug: zendure-rpc-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/zendure/agentic-access/zendure-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zendure-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zendure/rules/zendure-rules.yml
  title: ''
  type: Spectral
  url: rules/zendure-rules.yml
- group: design
  href: https://artifacts.apis.io/zendure/errors/zendure-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zendure-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zendure/conformance/zendure-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zendure-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zendure/llms/zendure-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zendure-llms.txt
- group: agent
  href: https://artifacts.apis.io/zendure/well-known/zendure-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zendure-well-known.yml
- group: other
  href: https://artifacts.apis.io/zendure/hosts/zendure-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zendure-hosts.yml
- group: other
  href: https://artifacts.apis.io/zendure/vendors/zendure-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zendure-vendors.yml
- group: build
  href: https://artifacts.apis.io/zendure/packages/zendure-packages.yml
  title: ''
  type: SDKs
  url: packages/zendure-packages.yml
- group: build
  href: https://artifacts.apis.io/zendure/packages/zendure-packages.yml
  title: ''
  type: Packages
  url: packages/zendure-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://zendure.com/pages/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zendure.com/pages/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.zendure.com/portal/en/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zendure.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://zendure.com/blogs/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Zendure
- group: company
  title: ''
  type: Blog
  url: https://zendure.com/blogs/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.zendure.com/
- group: auth
  href: https://artifacts.apis.io/zendure/security/zendure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zendure-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zendure.com
created: '2026-12-25'
description: Zendure is a global pioneer in plug‑in home energy management systems, offering a range of portable power stations, solar generators, and smart energy storage solutions. Their products, such as the SolarFlow series and PowerHub, provide reliable, on‑the‑go electricity for homes, outdoor activities, and emergency backup. Zendure focuses on sustainable, high‑capacity power technology, integrating advanced battery management, fast charging, and modular designs to meet diverse energy needs worldwide.
image: http://zendure.com/cdn/shop/files/zendure-intelligent-app-logo-supercharge.png?v=1720087907
layout: provider
modified: '2026-12-25'
name: Zendure
nav: Providers
network: true
overview: 'Zendure publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Properties API and Rpc API. Tagged areas include Energy, Hardware, Portable Power, Solar, and Sustainability.


  The Zendure catalog on APIs.io includes 1 Spectral governance ruleset.


  Zendure''s developer surface includes support, engineering blog, documentation, and 17 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Zendure API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: zendure-rules
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 13.2
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.71
  coverage:
    artifact_dirs: 15
    catalog_earned: 31.5
    catalog_earned_first_party: 0.0
    catalog_gap: 83.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 40.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Zendure Domain Security
  slug: zendure-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zendure
tags:
- Energy
- Hardware
- Portable Power
- Solar
- Sustainability
website: https://zendure.com
---
