---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: half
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/per-vices/security/per-vices-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/per-vices-domain-security.yml
- group: build
  href: https://artifacts.apis.io/per-vices/packages/per-vices-packages.yml
  title: Per Vices Developer Packages
  type: Packages
  url: packages/per-vices-packages.yml
- group: build
  href: https://artifacts.apis.io/per-vices/packages/per-vices-packages.yml
  title: Per Vices UHD / GNU Radio Developer Libraries
  type: SDKs
  url: packages/per-vices-packages.yml
- group: agent
  href: https://artifacts.apis.io/per-vices/llms/per-vices-llms.txt
  title: Per Vices llms.txt
  type: LLMsTxt
  url: llms/per-vices-llms.txt
- group: company
  title: Per Vices Website
  type: Website
  url: https://www.pervices.com
- group: company
  title: Per Vices Blog
  type: Blog
  url: https://www.pervices.com/blog
- group: operate
  title: Per Vices Support Portal
  type: Support
  url: https://support.pervices.com
- group: build
  title: Per Vices on GitHub
  type: GitHubOrganization
  url: https://github.com/pervices
- group: build
  title: Per Vices Example Programs and Applications
  type: SourceCode
  url: https://github.com/pervices/examples
- group: docs
  title: Per Vices Support and Documentation Site
  type: Documentation
  url: https://support.pervices.com/
- group: start
  title: 'PVHT-1: How to Physically Set Up a Per Vices SDR'
  type: GettingStarted
  url: https://support.pervices.com/how-to/pvht-1-physicalsetup/
- group: company
  title: Per Vices Blog RSS Feed
  type: BlogRSS
  url: https://www.pervices.com/feed/
- group: commercial
  title: Per Vices Pricing
  type: Pricing
  url: https://www.pervices.com/pricing/
- group: commercial
  title: Per Vices Terms and Conditions
  type: TermsOfService
  url: https://www.pervices.com/terms-conditions/
- group: commercial
  href: https://artifacts.apis.io/per-vices/plans/per-vices-plans-pricing.yml
  title: Per Vices Published Hardware Pricing
  type: Plans
  url: plans/per-vices-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/per-vices/rate-limits/per-vices-rate-limits.yml
  title: Per Vices Rate Limits (none published)
  type: RateLimits
  url: rate-limits/per-vices-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/per-vices/changelog/per-vices-changelog.yml
  title: Per Vices Firmware and Host Driver Releases
  type: ChangeLog
  url: changelog/per-vices-changelog.yml
- group: build
  href: https://artifacts.apis.io/per-vices/cli/per-vices-cli.yml
  title: Per Vices UHD Command-Line Utilities
  type: CLI
  url: cli/per-vices-cli.yml
- group: design
  href: https://artifacts.apis.io/per-vices/conventions/per-vices-conventions.yml
  title: Per Vices Device Control Interface Conventions
  type: Conventions
  url: conventions/per-vices-conventions.yml
- group: design
  href: https://artifacts.apis.io/per-vices/lifecycle/per-vices-lifecycle.yml
  title: Per Vices Release and Support Lifecycle
  type: Lifecycle
  url: lifecycle/per-vices-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/per-vices/terms/per-vices-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/per-vices-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/per-vices/eligibility/per-vices-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/per-vices-eligibility.yml
coverage:
  checked: '2026-08-14'
  detail: Per Vices manufactures software defined radio hardware — the product is a radio, and its control plane is device-local (an on-device web UI and socket.io channel on the SDR management port, default 192.168.10.2, plus the UHD state tree), so there is no internet-facing API to publish; every /.well-known/, /openapi.json, /swagger.json and /llms.txt path returned a genuine 404 on both www.pervices.com and support.pervices.com.
  evidence:
  - status: 404
    url: https://www.pervices.com/openapi.json
  - status: 404
    url: https://www.pervices.com/.well-known/agent-card.json
  - status: 404
    url: https://support.pervices.com/openapi.json
  - status: 200
    url: https://support.pervices.com/how-to/pvht-15-get-set-paths-uhd/
  reason: not-a-software-company
  state: none
created: '2026-07-17'
description: 'Per Vices Corporation is a Toronto-based company that designs and manufactures high-performance software defined radio (SDR) platforms, where signal tuning is handled in hardware while the remaining radio functionality runs in software so a single application-agnostic platform can serve many markets. Its product line includes Cyan (up to 16 independent radio chains, near-DC to 18 GHz), Crimson TNG (4 Rx / 4 Tx, near-DC to 6 GHz), Chestnut (near-DC to 9 GHz on an Intel Stratix 10 FPGA), and Calamine (receive-only, near-DC to 40 GHz). Per Vices ships open-source host software and firmware built on the UHD (USRP Hardware Driver) framework rather than a public web API; developers program the radios through the UHD C++ driver, GNU Radio integration, and example applications published on its GitHub org, with full integration support provided directly to customers. Control of the radio is device-local rather than internet-facing: an on-device web UI and socket.io channel on the SDR
  management port, plus the UHD state tree read and written with the uhd_manual_get / uhd_manual_set utilities. Unusually for its market, Per Vices publishes list prices for every platform configuration on a public pricing page. It publishes no public REST/OpenAPI web API surface, no MCP server and no A2A agent card; every /.well-known/ path returned 404 on both hosts on 2026-08-14.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/per-vices.png
layout: provider
modified: '2026-08-14'
name: Per Vices
nav: Providers
network: true
overview: 'Per Vices is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software Defined Radio, SDR, Radio Frequency, and Wireless.


  Per Vices'' developer surface includes engineering blog, support, documentation, getting-started guide, pricing, changelog, CLI, and 15 more developer resources.'
plans:
- name: Per Vices Plans Pricing
  plan_count: 13
  slug: per-vices-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Per Vices Rate Limits
  slug: per-vices-rate-limits
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.44
      facet: regulatory
      mean: 20.4
      score: 4.1
      weight: 0.15
    base: 26.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.19
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/per-vices/per-vices-2026-09-02T151029.png
security:
- kind: domain-security
  name: Per Vices Domain Security
  slug: per-vices-domain-security
  summary_line: TLSv1.3 · DMARC
slug: per-vices
tags:
- Company
- Software Defined Radio
- SDR
- Radio Frequency
- Wireless
- Hardware
- FPGA
- Telecommunications
- Embedded Systems
website: https://www.pervices.com
---
