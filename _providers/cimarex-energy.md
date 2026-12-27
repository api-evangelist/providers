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
- group: auth
  href: https://artifacts.apis.io/cimarex-energy/security/cimarex-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cimarex-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coterra.com/
- group: company
  title: ''
  type: SuccessorWebsite
  url: https://www.coterra.com/
- group: company
  title: ''
  type: News
  url: https://www.prnewswire.com/news-releases/cabot-oil--gas-and-cimarex-energy-complete-combination-forming-coterra-energy-301389768.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coterra.com/legal-notice/
- group: agent
  href: https://artifacts.apis.io/cimarex-energy/llms/cimarex-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cimarex-energy-llms.txt
coverage:
  checked: '2026-09-05'
  detail: Cimarex Energy was fully absorbed into Coterra Energy in October 2021 and its own domain is now broken — cimarex.com still resolves through Cloudflare but the origin presents no valid certificate, so every path including the site root answers HTTP 526 rather than redirecting anywhere; no developer/api/docs/data subdomain of cimarex.com resolves in DNS, there is no cimarex GitHub organization, and no first-party package exists on npm or PyPI.
  evidence:
  - status: 526
    url: https://cimarex.com/
  - status: 526
    url: https://cimarex.com/.well-known/api-catalog
  - status: 404
    url: https://www.coterra.com/openapi.json
  - status: 403
    url: https://www.coterra.com/.well-known/security.txt
  - status: 404
    url: https://www.coterra.com/privacy-policy/
  reason: defunct
  state: none
created: '2025-02-21'
description: 'Cimarex Energy was an independent oil and gas exploration and production company headquartered in Denver, Colorado, with operations focused in the Permian Basin and the Mid-Continent. In October 2021 Cimarex Energy combined with Cabot Oil & Gas Corporation to form Coterra Energy (NYSE: CTRA). No public Cimarex-branded developer APIs exist; all current digital channels and any future API offerings are part of Coterra Energy.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cimarex-energy.png
layout: provider
modified: '2026-09-15'
name: Cimarex Energy
nav: Providers
network: true
overview: 'Cimarex Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Defunct, Energy, Merger, Oil and Gas, and Permian Basin.


  Cimarex Energy''s developer surface includes product news and 5 more developer resources.'
press:
- date: ''
  title: Cimarex Energy Co. News and Press Releases
  url: https://www.prnewswire.com/news/cimarex-energy-co./?page=2
- date: ''
  title: 'Devon Energy: An Oil Company With An AI Obsession'
  url: https://seekingalpha.com/article/4856912-devon-energy-an-oil-company-with-an-ai-obsession
- date: ''
  title: Cabot Oil & Gas Corporation and Cimarex Energy have ...
  url: https://www.linkedin.com/posts/coterra-energy_cabot-oil-gas-corporation-and-cimarex-energy-activity-6849697849010077696-IA6p
- date: ''
  title: Kimmeridge Calls for Overhaul at Coterra, Says 2021 ...
  url: https://energynow.com/2025/11/kimmeridge-calls-for-overhaul-at-coterra-says-2021-merger-a-failure/
- date: ''
  title: OAG Analytics Announces Strategic Partnership with Cimarex ...
  url: https://www.prnewswire.com/news-releases/oag-analytics-announces-strategic-partnership-with-cimarex-energy-300890540.html
random_paper: 0
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 8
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
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cimarex-energy/cimarex-energy-2026-06-20T174342.png
security:
- kind: domain-security
  name: Cimarex Energy Domain Security
  slug: cimarex-energy-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: cimarex-energy
tags:
- Defunct
- Energy
- Merger
- Oil and Gas
- Permian Basin
- Fortune 1000
website: https://www.coterra.com/
---
