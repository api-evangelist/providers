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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.uhnder.com/news/
- group: company
  title: ''
  type: Website
  url: https://www.uhnder.com/
- group: other
  title: ''
  type: Products
  url: https://www.uhnder.com/products/
- group: auth
  title: ''
  type: Compliance
  url: https://www.uhnder.com/quality
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uhnder.com/site/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uhnder.com/site/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: mailto:info@uhnder.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uhnder
- group: company
  title: ''
  type: Investors
  url: https://forgeglobal.com/uhnder_stock/
- group: design
  href: https://artifacts.apis.io/uhnder/conformance/uhnder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uhnder-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uhnder/llms/uhnder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uhnder-llms.txt
- group: auth
  href: https://artifacts.apis.io/uhnder/security/uhnder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uhnder-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/uhnder/terms/uhnder-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uhnder-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uhnder/privacy/uhnder-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uhnder-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/uhnder/compliance/uhnder-compliance.yml
  title: ''
  type: Attestations
  url: compliance/uhnder-compliance.yml
- group: other
  href: https://artifacts.apis.io/uhnder/eligibility/uhnder-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uhnder-eligibility.yml
coverage:
  checked: '2026-08-05'
  detail: Uhnder's S80/S81 product briefs advertise an "ASPICE Qualified SDK with Ready-to-Integrate APIs", but the SDK is only obtainable through a commercial automotive customer relationship — the products page offers no download, registration or documentation link, only info@uhnder.com, and every candidate developer host (developer./docs./api./portal./sdk.uhnder.com) is NXDOMAIN.
  evidence:
  - status: 200
    url: https://www.uhnder.com/products/
  - status: 200
    url: https://www.uhnder.com/images/data/S81_PTB_v1.0_(1)_.pdf
  - status: 404
    url: https://www.uhnder.com/openapi.json
  - status: 404
    url: https://www.uhnder.com/llms.txt
  - status: 404
    url: https://www.uhnder.com/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/orgs/uhnder
  reason: sales-gate
  state: gated
created: '2026-08-05'
description: 'Uhnder is an Austin, Texas fabless semiconductor company founded in 2015 that designs the S80 and S81 77 GHz 4D digital imaging Radar-on-Chip (RoC) for automotive ADAS and automated mobility. Its Digital Code Modulation (DCM) approach on a 28nm RF CMOS process replaces analog FMCW radar with a software-defined sensor, and each RoC ships with an ASPICE-qualified Software Development Kit carrying ready-to-integrate software APIs, on-chip user algorithm support and system tools for Tier-1 and OEM radar stacks. Uhnder is a chip supplier rather than a web-API provider: the SDK and its APIs are embedded interfaces delivered under a commercial customer relationship, and the company publishes no public developer portal, documentation host or machine-readable API contract.'
image: https://www.uhnder.com/images/data/Uhnder_Logo.svg
layout: provider
modified: '2026-10-06'
name: Uhnder
nav: Providers
network: true
overview: 'Uhnder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Automotive, Radar, and ADAS.


  Uhnder''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 16.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uhnder/uhnder-2026-09-02T164735.png
security:
- kind: domain-security
  name: Uhnder Domain Security
  slug: uhnder-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uhnder
tags:
- Company
- Semiconductors
- Automotive
- Radar
- ADAS
- Sensors
- Embedded
- Autonomous Vehicles
- Hardware
website: https://www.uhnder.com/
---
