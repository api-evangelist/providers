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
  href: https://artifacts.apis.io/cognizer-ai/vendors/cognizer-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cognizer-ai-vendors.yml
- group: other
  href: https://artifacts.apis.io/cognizer-ai/hosts/cognizer-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cognizer-ai-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.cognizer.ai/hc/en-us
- group: auth
  href: https://artifacts.apis.io/cognizer-ai/security/cognizer-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cognizer-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cognizer.ai
coverage:
  checked: '2026-10-09'
  detail: The main site https://cognizer.ai returns a JavaScript shell with no machine‑readable documentation.
  evidence:
  - status: 202
    url: https://cognizer.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-09'
description: Cognizer Inc is a contract intelligence AI vendor serving enterprises, SaaS vendors, and legal service providers. Their Agentic AI platform discovers contracts and structures key data elements, streamlining business processes and enabling informed decision making. Based in Pleasanton, California, Cognizer focuses on advanced contract intelligence challenges using cutting‑edge AI technology.
layout: provider
modified: '2026-10-09'
name: Cognizer AI
nav: Providers
network: true
overview: 'Cognizer AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Contract Intelligence, Software-as-a-Service, and Legal Tech.


  Cognizer AI''s developer surface includes support and 4 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.45
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cognizer-ai/cognizer-ai-2026-11-03T124756.png
security:
- kind: domain-security
  name: Cognizer AI Domain Security
  slug: cognizer-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cognizer-ai
tags:
- Company
- Artificial Intelligence
- Contract Intelligence
- Software-as-a-Service
- Legal Tech
website: https://cognizer.ai
---
