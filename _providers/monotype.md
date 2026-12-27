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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer portal for Monotype APIs providing font management and licensing integration.
  name: Monotype API
  slug: monotype-api-2
- baseURL: https://api.monotype.com
  baseurl_source: declared
  description: 'Monotype API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Monotype API
  slug: monotype-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/monotype/rules/monotype-rules.yml
  title: ''
  type: Spectral
  url: rules/monotype-rules.yml
- group: design
  href: https://artifacts.apis.io/monotype/vocabulary/monotype-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/monotype-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/monotype/conformance/monotype-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monotype-conformance.yml
- group: agent
  href: https://artifacts.apis.io/monotype/llms/monotype-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monotype-llms.txt
- group: auth
  href: https://artifacts.apis.io/monotype/well-known/monotype-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/monotype-support-security.txt
- group: agent
  href: https://artifacts.apis.io/monotype/well-known/monotype-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monotype-well-known.yml
- group: other
  href: https://artifacts.apis.io/monotype/hosts/monotype-hosts.yml
  title: ''
  type: Hosts
  url: hosts/monotype-hosts.yml
- group: other
  href: https://artifacts.apis.io/monotype/vendors/monotype-vendors.yml
  title: ''
  type: Vendors
  url: vendors/monotype-vendors.yml
- group: build
  href: https://artifacts.apis.io/monotype/packages/monotype-packages.yml
  title: ''
  type: SDKs
  url: packages/monotype-packages.yml
- group: build
  href: https://artifacts.apis.io/monotype/packages/monotype-packages.yml
  title: ''
  type: Packages
  url: packages/monotype-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.monotype.com/legal/terms-use
- group: operate
  title: ''
  type: Support
  url: https://support.monotype.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.monotype.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.monotype.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.monotype.com/company/news/monotype-team-honored-73rd-annual-technology-and-engineering-emmys-ceremony
- group: start
  href: https://secure.monotype.com/u/login/identifier?state=hKFo2SBZMFRScU5YeEFBcFdLUlE1UG5JWl91WjNVcm9sSTJEaqFur3VuaXZlcnNhbC1sb2dpbqN0aWTZIFVYZmcyOGhKQUVTXzR4TkJrTnpSRV9VM25CM2pTbTd2o2NpZNkgdlI5THBoVVI1N2JhY3VFWHdVQzlTYVpPb2xCNUZ1Zzk&ui_locales=en??utm_source=monotype.com
  title: ''
  type: Login
  url: https://secure.monotype.com/u/login/identifier?state=hKFo2SBZMFRScU5YeEFBcFdLUlE1UG5JWl91WjNVcm9sSTJEaqFur3VuaXZlcnNhbC1sb2dpbqN0aWTZIFVYZmcyOGhKQUVTXzR4TkJrTnpSRV9VM25CM2pTbTd2o2NpZNkgdlI5THBoVVI1N2JhY3VFWHdVQzlTYVpPb2xCNUZ1Zzk&ui_locales=en??utm_source=monotype.com&utm_medium=referral&utm_campaign=mtf-login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.monotype.com/Developers
- group: docs
  title: ''
  type: Documentation
  url: https://developer.monotype.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Monotype
- group: auth
  href: https://artifacts.apis.io/monotype/security/monotype-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monotype-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monotype.com/
coverage:
  checked: '2026-11-16'
  detail: OpenAPI endpoints return HTML pages instead of machine‑readable JSON/YAML, preventing contract discovery.
  evidence:
  - status: 200
    url: https://fonts-api.monotype.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Monotype provides a comprehensive platform for font management, licensing, and typography services. It offers a vast library of typefaces, tools for brand consistency, and APIs that enable developers to integrate font selection, licensing, and usage analytics into their applications. The company serves designers, brands, and enterprises seeking high‑quality typographic solutions and seamless digital font delivery.
image: https://www.monotype.com/sites/default/files/2026-04/p_m_creative.jpg
layout: provider
modified: '2026-11-16'
name: Monotype
nav: Providers
network: true
overview: 'Monotype is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fonts, Font Management, Typography, Creative Services, and Enterprise Software.


  The Monotype catalog on APIs.io includes 1 Spectral governance ruleset.


  Monotype''s developer surface includes support, documentation, and 19 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Monotype API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: monotype-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 27.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.68
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 20.9
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.7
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
security:
- kind: domain-security
  name: Monotype Domain Security
  slug: monotype-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: monotype
tags:
- Fonts
- Font Management
- Typography
- Creative Services
- Enterprise Software
- Licensing
website: https://monotype.com/
---
