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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/aemon/hosts/aemon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aemon-hosts.yml
- group: build
  href: https://artifacts.apis.io/aemon/integrations/aemon-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aemon-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aemon/vendors/aemon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aemon-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aemon/security/aemon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aemon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aemon.ai/
- group: other
  title: ''
  type: CompanyProfile
  url: https://www.ycombinator.com/companies/aemon
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://aemon.ai/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Aemon is an autonomous AI research-and-development engineer founded in 2025 by Ray Xu and Richard Zhou and backed by Y Combinator (Winter 2026 batch). It tackles engineering problems by reading state-of-the-art research, then generating, testing, and evolving thousands of candidate approaches at machine speed to discover optimal solutions that can exceed human expertise. The team set a new world record on the NP-hard circle-packing optimization problem for under $10 of compute, surpassing a prior Google DeepMind result. Based in San Francisco, Aemon offers an early-stage, demo-first enterprise product. While it currently publishes no public developer API, SDKs, or documentation surface, its innovative platform promises to accelerate AI-driven R&D across industries.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aemon.png
layout: provider
modified: '2026-07-17'
name: Aemon
nav: Providers
network: true
overview: Aemon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Research, and Optimization.
random_paper: 8
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.95
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aemon/aemon-2026-07-25T181715.png
security:
- kind: domain-security
  name: Aemon Domain Security
  slug: aemon-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aemon
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Research
- Optimization
- Autonomous Agents
- Developer Tools
- Y Combinator
website: https://aemon.ai/
---
