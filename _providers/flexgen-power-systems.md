---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.flexgen.com/
- group: company
  title: ''
  type: Blog
  url: https://www.flexgen.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.flexgen.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flexgen-power
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flexgen.com/privacy
- group: auth
  href: https://artifacts.apis.io/flexgen-power-systems/security/flexgen-power-systems-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flexgen-power-systems-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flexgen-power-systems/conformance/flexgen-power-systems-conformance.yml
  title: ''
  type: Compliance
  url: conformance/flexgen-power-systems-conformance.yml
- group: design
  href: https://artifacts.apis.io/flexgen-power-systems/conformance/flexgen-power-systems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flexgen-power-systems-conformance.yml
- group: auth
  href: https://artifacts.apis.io/flexgen-power-systems/security/flexgen-power-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexgen-power-systems-domain-security.yml
- group: build
  href: https://artifacts.apis.io/flexgen-power-systems/packages/flexgen-power-systems-packages.yml
  title: ''
  type: Packages
  url: packages/flexgen-power-systems-packages.yml
- group: commercial
  href: https://artifacts.apis.io/flexgen-power-systems/plans/flexgen-power-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flexgen-power-systems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flexgen-power-systems/rate-limits/flexgen-power-systems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flexgen-power-systems-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/flexgen-power-systems/llms/flexgen-power-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flexgen-power-systems-llms.txt
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/flexgen-power-systems_stock/
- group: other
  href: https://artifacts.apis.io/flexgen-power-systems/privacy/flexgen-power-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flexgen-power-systems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flexgen-power-systems/compliance/flexgen-power-systems-compliance.yml
  title: ''
  type: Attestations
  url: compliance/flexgen-power-systems-compliance.yml
coverage:
  checked: '2026-08-16'
  detail: FlexGen markets "automated APIs" and "historian data API access" as HybridOS features but publishes no developer portal or reference anywhere on flexgen.com — api./docs./developer. subdomains do not resolve in DNS, and the only route to HybridOS documentation is the login-gated Noloco customer portal at portal.flexgen.com, which requires an active tenant.
  evidence:
  - status: 200
    url: https://www.flexgen.com/software/hybridos-energy-management-system
  - status: 200
    url: https://portal.flexgen.com/
  - status: 404
    url: https://www.flexgen.com/openapi.json
  - status: 404
    url: https://www.flexgen.com/llms.txt
  - status: 404
    url: https://www.flexgen.com/.well-known/api-catalog
  reason: customer-only-docs
  state: gated
created: '2026-08-16'
description: FlexGen Power Systems is a Durham, North Carolina energy storage technology company founded in 2009 that designs, integrates and operates grid-scale battery energy storage systems (BESS) and the software that runs them. Its flagship product is HybridOS, a hardware-agnostic energy management system (EMS) for multi-source, multi-site battery and solar portfolios, alongside HybridOS Control BMS (a US-built battery management system), a solar power plant controller (PPC), EMS retrofit, activation and lifecycle services, and data-center power solutions. FlexGen has been named a BloombergNEF Tier 1 energy storage company, acquired Clean Energy Services (CES) and the assets of Powin, and states that HybridOS exposes automated APIs and historian data API access to customers. No public developer portal, API reference or machine-readable specification is published; the HybridOS API surface is reached only through customer deployments and the login-gated FlexGen customer portal.
image: https://www.flexgen.com/themes/custom/flexgen/logo.svg
layout: provider
modified: '2026-08-16'
name: FlexGen Power Systems
nav: Providers
network: true
overview: 'FlexGen Power Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Energy Storage, Battery Energy Storage, and Energy Management.


  FlexGen Power Systems'' developer surface includes engineering blog, support, and 14 more developer resources.'
plans:
- name: FlexGen Power Systems Plans Pricing
  plan_count: 0
  slug: flexgen-power-systems-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: FlexGen Power Systems Rate Limits
  slug: flexgen-power-systems-rate-limits
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 13.2
      score: 12.8
      weight: 0.15
    base: 14.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.93
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 14.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flexgen-power-systems/flexgen-power-systems-2026-09-02T145524.png
security:
- kind: domain-security
  name: FlexGen Power Systems Domain Security
  slug: flexgen-power-systems-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: FlexGen Power Systems Trust Center
  slug: flexgen-power-systems-trust-center
  summary_line: ISO 9001:2015
slug: flexgen-power-systems
tags:
- Company
- Energy
- Energy Storage
- Battery Energy Storage
- Energy Management
- Grid
- Utilities
- Renewable Energy
- Industrial IoT
- SCADA
website: https://www.flexgen.com/
---
