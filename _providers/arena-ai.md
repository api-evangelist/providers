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
- group: other
  href: https://artifacts.apis.io/arena-ai/hosts/arena-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arena-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/arena-ai/vendors/arena-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arena-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.arenaphysica.com/news
- group: auth
  href: https://artifacts.apis.io/arena-ai/security/arena-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arena-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arenaphysica.com/
- group: company
  title: ''
  type: Careers
  url: https://arenaphysica.com/careers
- group: company
  title: ''
  type: Blog
  url: https://arenaphysica.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arenaphysica.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arenaphysica.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/arena-ai/terms/arena-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arena-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arena-ai/privacy/arena-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arena-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arena-ai/eligibility/arena-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arena-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/arena-ai/data-license/arena-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arena-ai-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: No public documentation or machine‑readable API specification was found on the provider's site.
  evidence:
  - status: 200
    url: https://arenaphysica.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Arena AI (now operating as Arena Physica) is a New York-headquartered applied-research company building what it calls "electromagnetic superintelligence." Its flagship product, Atlas, is an AI-powered hardware-engineering platform that pairs general intelligence with deterministic physics models to accelerate the design, verification, and debugging of electronic and RF hardware. Atlas ingests telemetry, schematics, CAD files, and firmware, then connects via API or MCP (Model Context Protocol) to engineering toolchains such as Jira, GitHub, Altium, Cadence, and SPICE simulators, and to test equipment from vendors like Keysight and Tektronix. Atlas RF Studio, the company's RF design tool, is currently in beta. The company operates from New York City (HQ), San Francisco, and Los Angeles.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arena-ai.png
layout: provider
modified: '2026-07-18'
name: Arena AI
nav: Providers
network: true
overview: 'Arena AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Saas, Artificial Intelligence, Hardware Engineering, and Radio Frequency.


  Arena AI''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.58
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arena-ai/arena-ai-2026-07-25T201121.png
security:
- kind: domain-security
  name: Arena AI Domain Security
  slug: arena-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arena-ai
tags:
- Company
- Enterprise Saas
- Artificial Intelligence
- Hardware Engineering
- Radio Frequency
- Electromagnetics
- MCP
- Applied Research
- Semiconductors
- Enterprise
- Data
- Analytics
website: https://arenaphysica.com/
---
