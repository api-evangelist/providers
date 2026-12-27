---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for WattCarbon developers portal providing access to energy market data and tools.
  name: WattCarbon API
  slug: wattcarbon-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/wattcarbon/overlays/wattcarbon-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wattcarbon-openapi-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/wattcarbon/plans/wattcarbon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wattcarbon-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wattcarbon/rules/wattcarbon-rules.yml
  title: ''
  type: Spectral
  url: rules/wattcarbon-rules.yml
- group: design
  href: https://artifacts.apis.io/wattcarbon/json-ld/wattcarbon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wattcarbon-context.jsonld
- group: design
  href: https://artifacts.apis.io/wattcarbon/vocabulary/wattcarbon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wattcarbon-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wattcarbon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wattcarbon/data-model/wattcarbon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wattcarbon-data-model.yml
- group: auth
  href: https://artifacts.apis.io/wattcarbon/authentication/wattcarbon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wattcarbon-authentication.yml
- group: design
  href: https://artifacts.apis.io/wattcarbon/errors/wattcarbon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wattcarbon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wattcarbon/conformance/wattcarbon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wattcarbon-conformance.yml
- group: other
  href: https://artifacts.apis.io/wattcarbon/hosts/wattcarbon-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wattcarbon-hosts.yml
- group: other
  href: https://artifacts.apis.io/wattcarbon/vendors/wattcarbon-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wattcarbon-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wattcarbon.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wattcarbon.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wattcarbon.com/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.wattcarbon.com/developers
- group: company
  title: ''
  type: Blog
  url: https://blog.wattcarbon.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wattcarbon.com/data-onboarding/onboarding-guide/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wattcarbon.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wattcarbon.com/api-reference/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wattcarbon
- group: auth
  href: https://artifacts.apis.io/wattcarbon/security/wattcarbon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wattcarbon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wattcarbon.com
coverage:
  checked: '2026-12-25'
  detail: Developers portal provides documentation but no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.wattcarbon.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: WattCarbon runs demand‑side energy markets, enabling the procurement of capacity from homes and buildings to cut emissions and deliver community benefits. It measures every project hour by hour, providing transparent certificates and provable claims for distributed energy transactions. The platform supports independent record‑keeping for distributed energy assets, fostering sustainable energy consumption and community impact.
image: https://www.wattcarbon.com/_astro/unfurl.B1r_64_E.png
jsonld:
- class_count: 120
  name: Wattcarbon Context
  property_count: 380
  slug: wattcarbon-context
layout: provider
modified: '2026-12-25'
name: WattCarbon
nav: Providers
network: true
overview: 'WattCarbon publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Sustainability, Distributed Energy, Marketplace, and Carbon.


  The WattCarbon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WattCarbon''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 17 more developer resources.'
plans:
- name: WattCarbon Plans Pricing
  plan_count: 2
  slug: wattcarbon-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: WattCarbon API Rules
  rule_count: 65
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 16
  slug: wattcarbon-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 13.2
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 32.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.53
  coverage:
    artifact_dirs: 20
    catalog_earned: 56.8
    catalog_earned_first_party: 8.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 52.9
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: WattCarbon Authentication
  slug: wattcarbon-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: WattCarbon Domain Security
  slug: wattcarbon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: wattcarbon-upload-meter-intervals
  slug: wattcarbon-upload-meter-intervals
  url: https://artifacts.apis.io/wattcarbon/skills/wattcarbon-upload-meter-intervals.md
slug: wattcarbon
tags:
- Energy
- Sustainability
- Distributed Energy
- Marketplace
- Carbon
website: https://www.wattcarbon.com
---
