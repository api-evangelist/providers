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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/dreamscape-immersive/security/dreamscape-immersive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dreamscape-immersive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dreamscapeimmersive.com/
- group: company
  title: ''
  type: Careers
  url: https://dreamscape-immersive.breezy.hr
- group: other
  title: Forge Global secondary-market listing
  type: Profile
  url: https://forgeglobal.com/dreamscape-immersive_stock/
- group: agent
  href: https://artifacts.apis.io/dreamscape-immersive/llms/dreamscape-immersive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dreamscape-immersive-llms.txt
- group: commercial
  href: https://artifacts.apis.io/dreamscape-immersive/plans/dreamscape-immersive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dreamscape-immersive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dreamscape-immersive/rate-limits/dreamscape-immersive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dreamscape-immersive-rate-limits.yml
coverage:
  checked: '2026-08-12'
  detail: Dreamscape Immersive is a location-based VR venue operator with no developer program at all — the two backends its consumer booking site calls, api.techscapevr.com and api.hq.dev.techscapevr.com (resolved from REACT_APP_API_DOMAIN in the shipped React bundle), are private AWS API Gateway hosts that answer 403 {"message":"Forbidden"} to every anonymous path including /openapi.json and /graphql; no developer subdomain exists at all (api., developer., developers., docs. and status..dreamscapeimmersive.com and the techscapevr.com apex all fail DNS), and the website itself returns a genuine HTTP 404 for every path except /, /index.html and /manifest.json, including /robots.txt, /llms.txt and every /.well-known/ path.
  evidence:
  - status: 403
    url: https://api.techscapevr.com/openapi.json
  - status: 403
    url: https://api.hq.dev.techscapevr.com/openapi.json
  - status: 404
    url: https://dreamscapeimmersive.com/llms.txt
  - status: 404
    url: https://dreamscapeimmersive.com/.well-known/agent-card.json
  - status: 404
    url: https://dreamscapeimmersive.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: Dreamscape Immersive is an entertainment and technology company founded in 2016 and headquartered in Culver City, California, that produces story-based, full-roam virtual reality experiences in which up to six people share a physical stage and see fully rendered avatars of one another inside a virtual 3D environment. It operates location-based VR venues in the United States, licenses its platform to international operators, and is a partner in the Dreamscape Learn education joint venture. Its public surface is a consumer ticketing and booking website; as of August 2026 the company publishes no developer portal, API documentation, SDK, or machine-readable specification, and the single backend its website calls is a private, key-gated AWS API Gateway host that returns 403 to anonymous requests.
image: https://s3.amazonaws.com/dreamscape-web/ds_metadata.jpg
layout: provider
modified: '2026-08-12'
name: Dreamscape Immersive
nav: Providers
network: true
overview: Dreamscape Immersive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Reality, Immersive Experiences, Location-Based Entertainment, and Entertainment.
plans:
- name: Dreamscape Immersive Plans Pricing
  plan_count: 0
  slug: dreamscape-immersive-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Dreamscape Immersive Rate Limits
  slug: dreamscape-immersive-rate-limits
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.95
  coverage:
    artifact_dirs: 7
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dreamscape-immersive/dreamscape-immersive-2026-09-02T145320.png
security:
- kind: domain-security
  name: Dreamscape Immersive Domain Security
  slug: dreamscape-immersive-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dreamscape-immersive
tags:
- Company
- Virtual Reality
- Immersive Experiences
- Location-Based Entertainment
- Entertainment
- Media
- Ticketing
- Education Technology
website: https://dreamscapeimmersive.com/
---
