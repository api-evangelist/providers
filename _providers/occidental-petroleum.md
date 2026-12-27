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
  href: https://artifacts.apis.io/occidental-petroleum/hosts/occidental-petroleum-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/occidental-petroleum-hosts.yml
- group: build
  href: https://artifacts.apis.io/occidental-petroleum/integrations/occidental-petroleum-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/occidental-petroleum-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/occidental-petroleum/vendors/occidental-petroleum-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/occidental-petroleum-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oxy.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oxy.com/privacy-statement
- group: company
  title: ''
  type: Newsroom
  url: https://www.oxy.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.oxy.com/about/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.oxy.com/news/
- group: auth
  href: https://artifacts.apis.io/occidental-petroleum/security/occidental-petroleum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/occidental-petroleum-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oxy
- group: company
  title: ''
  type: Website
  url: https://www.oxy.com
coverage:
  checked: '2026-12-23'
  detail: The company’s public website provides only corporate information and no developer or API documentation.
  evidence:
  - status: 200
    url: https://www.oxy.com
  reason: not-a-software-company
  state: none
description: Occidental Petroleum Corporation (Oxy) is a global oil and gas exploration and production company headquartered in Houston, Texas. It operates across the United States, the Middle East, Africa, and Latin America, focusing on upstream activities such as oil and natural gas extraction, as well as midstream and chemical manufacturing. Oxy emphasizes safety, sustainability, and innovative technologies, including carbon capture, direct air capture, and low‑carbon power projects, while maintaining a commitment to community investment and responsible resource development. Occidental Petroleum Corporation (Oxy) is a global oil and gas exploration and production company headquartered in Houston, Texas. It operates across the United States, the Middle East, Africa, and Latin America, focusing on upstream activities such as oil and natural gas extraction, as well as midstream and chemical manufacturing. Oxy emphasizes safety, sustainability, and innovative technologies, including carbon
  capture, direct air capture, and low‑carbon power projects, while maintaining a commitment to community investment and responsible resource development.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/occidental-petroleum.png
layout: provider
modified: '2026-10-06'
name: Occidental Petroleum
nav: Providers
network: true
overview: 'Occidental Petroleum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Deepwater, Energy, Natural Gas, and Oil and Gas.


  Occidental Petroleum''s developer surface includes engineering blog and 10 more developer resources.'
press:
- date: '2026-05-25'
  title: Q4 2024 Occidental Petroleum Corp Earnings Call on ...
  url: https://www.oxy.com/siteassets/documents/investors/quarterly-earnings/oxy4q24transcript.pdf
- date: '2026-05-25'
  title: 'Occidental Petroleum AI Initiatives for 2025: Key Projects, ...'
  url: https://enkiai.com/occidental-petroleum-ai-initiatives-for-2025-key-projects-strategies-and-partnerships/
- date: '2026-05-25'
  title: White & Case Advises Occidental Petroleum on Net ...
  url: https://www.whitecase.com/news/press-release/white-case-advises-occidental-petroleum-net-powers-us15-billion-business
- date: '2026-05-25'
  title: Oxy Saves $4 Million With Native MongoDB Solution That ...
  url: https://www.mongodb.com/solutions/customer-case-studies/occidental-petroleum
- date: '2026-05-25'
  title: Chief Executive Vicki Hollub said last week that Occidental ...
  url: https://www.facebook.com/forbes/posts/chief-executive-vicki-hollub-said-last-week-that-occidental-petroleum-engineers-/1062382229085100/
random_paper: 0
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.89
  coverage:
    artifact_dirs: 13
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.6
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 2.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/occidental-petroleum/occidental-petroleum-2026-06-20T190556.png
security:
- kind: domain-security
  name: Occidental Petroleum Domain Security
  slug: occidental-petroleum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: occidental-petroleum
tags:
- Fortune 500
- Deepwater
- Energy
- Natural Gas
- Oil and Gas
- Petroleum
- Upstream
website: https://www.oxy.com
---
