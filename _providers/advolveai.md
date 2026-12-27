---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/advolveai/plans/advolveai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/advolveai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/advolveai/security/advolveai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advolveai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://advolve.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/advolve-ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/advolve
coverage:
  checked: '2026-08-12'
  detail: Advolve sells an AI-run performance-marketing service through a five-page marketing SPA and a Cloudflare Access-protected customer console at app.advolve.ai — there is no developer portal, no API reference, no SDK and no public API host, and the only Advolve API hostname published anywhere (landing-page-api.advolve.ai, the site's own contact-form backend) no longer resolves.
  evidence:
  - status: 200
    url: https://advolve.ai/openapi.json
  - status: 200
    url: https://advolve.ai/.well-known/agent-card.json
  - status: 200
    url: https://advolve.ai/sitemap.xml
  - status: 302
    url: https://app.advolve.ai/
  - status: 0
    url: https://landing-page-api.advolve.ai/contacts
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Advolve.AI is an AI-driven performance-marketing and customer-acquisition platform for e-commerce brands and marketplaces, offering an end-to-end solution to automate, scale, and optimize paid media and digital advertising, including a patent-pending creative-optimization capability that tunes interactive ad elements (messaging, graphics, colors, fonts). Founded in 2023 and headquartered in Sao Paulo, Brazil, Advolve was backed by Prosus Ventures and Valor Capital and was acquired by iFood (Prosus group) in November 2025 to power iFood Ads across Latin America. Advolve publishes a marketing website only; as of enrichment it exposes no public developer program, API, SDKs, or documentation surface.
image: https://advolve.ai/images/og-image.png
layout: provider
modified: '2026-08-12'
name: Advolve.AI
nav: Providers
network: true
overview: Advolve.AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Advertising, Marketing, and AdTech.
plans:
- name: Advolve.AI Plans Pricing
  plan_count: 0
  slug: advolveai-plans-pricing
random_paper: 35
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.64
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/advolveai/advolveai-2026-07-25T181710.png
security:
- kind: domain-security
  name: Advolve.AI Domain Security
  slug: advolveai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: advolveai
tags:
- Company
- Artificial Intelligence
- Advertising
- Marketing
- AdTech
- MarTech
- Performance Marketing
- E-Commerce
- Brazil
website: https://advolve.ai
---
