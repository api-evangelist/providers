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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.exein.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/exein-io
- group: docs
  title: ''
  type: Documentation
  url: https://pulsar.sh/docs/
- group: company
  title: ''
  type: Blog
  url: https://www.exein.io/blog
- group: start
  title: ''
  type: Login
  url: https://analyzer.exein.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exein.io/privacy-policy
- group: build
  href: https://artifacts.apis.io/exein/packages/exein-packages.yml
  title: ''
  type: Packages
  url: packages/exein-packages.yml
- group: build
  href: https://artifacts.apis.io/exein/cli/exein-cli.yml
  title: ''
  type: CLI
  url: cli/exein-cli.yml
- group: agent
  href: https://artifacts.apis.io/exein/llms/exein-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exein-llms.txt
- group: auth
  href: https://artifacts.apis.io/exein/security/exein-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exein-domain-security.yml
- group: other
  href: https://artifacts.apis.io/exein/privacy/exein-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/exein-privacy-policy.yml
created: '2026-07-17'
description: Exein is a Physical AI and embedded/IoT cybersecurity company (Italy) that secures connected devices, firmware, and Linux/RTOS embedded systems. Its platform pairs on-device runtime threat detection (Exein Runtime) with AI-powered firmware analysis and SBOM ingestion (Exein Analyzer), mapping findings to standards including the EU Cyber Resilience Act, ETSI EN 303-645, IEC 62443, RED 3.3, and the US Cyber Trust Mark. Exein does not publish a hosted public REST API; its developer surface is open-source security tooling in the exein-io GitHub organization — notably Pulsar (an eBPF-powered runtime security agent) and Kepler (a NIST-based CVE lookup store and API). Surfaced as a portfolio company of balderton-capital, hv-capital, and partech.
image: https://cdn.prod.website-files.com/685fce904fe880c8d21eee20/6a58a6a017fa871a4e8fc146_f9fb707b4efeb3f4bb7903fc002bbc42_OGP.png
layout: provider
modified: '2026-07-19'
name: exein
nav: Providers
network: true
overview: 'exein is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, IoT, and Embedded.


  exein''s developer surface includes documentation, engineering blog, CLI, and 8 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/exein/exein-2026-10-11T184851.png
security:
- kind: domain-security
  name: exein Domain Security
  slug: exein-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exein
tags:
- Company
- Security
- Cybersecurity
- IoT
- Embedded
- Firmware
- Runtime Security
- eBPF
- Physical AI
- Compliance
website: https://www.exein.io/
---
