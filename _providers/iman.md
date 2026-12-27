---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://imaninvest.com'', ''status'': 301, ''note'': ''declared website redirects to https://imanum.app/ — a different registrable domain (imaninvest.com -> imanum.app), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/iman/security/iman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iman-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imaninvest.com
- group: start
  title: How IMAN Works
  type: GettingStarted
  url: https://imaninvest.com/en/how-it-works
- group: operate
  title: FAQ
  type: Support
  url: https://imaninvest.com/en/question
- group: other
  title: IMAN Invest on Google Play
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=udevs.iman_invest
- group: other
  title: IMANUM on the App Store
  type: AppStore
  url: https://apps.apple.com/us/app/imanum/id1625307273
- group: company
  title: IMAN on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/imaninvest
created: '2026-07-17'
description: 'IMAN (mobile app IMANUM, operated by IMAN CAPITAL LTD) is a halal fintech and Islamic-finance super-app serving Muslim-majority, largely unbanked markets in Central Asia. Headquartered in Uzbekistan and expanding into Kazakhstan, Pakistan, South Asia and MENA, IMAN bundles Sharia-compliant financial products into a single consumer app: IMAN Invest, a faith-based investing platform where users and IMAN enter Mudarabah contracts to finance real trade in goods, and IMAN Pay, an interest-free buy-now-pay-later / point-of-sale installment product for the previously unbanked. All services are certified compliant with Islamic finance principles by scholars including the Muslim Board of Uzbekistan. IMAN was the first Central Asian startup backed by 500 Global and has raised over $6M from strategic and institutional investors.'
image: https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/90/37/34/9037340a-f762-e529-921e-1a1c5b6b29da/AppIcon-prod-0-0-1x_U007emarketing-0-11-0-85-220.png/512x512bb.jpg
layout: provider
modified: '2026-07-19'
name: Iman
nav: Providers
network: true
overview: 'Iman is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Islamic Finance, Halal Investing, and Sharia-Compliant.


  Iman''s developer surface includes getting-started guide, support, and 5 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 8.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.46
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - uzbekistan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iman/iman-2026-07-25T222121.png
security:
- kind: domain-security
  name: Iman Domain Security
  slug: iman-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iman
tags:
- Company
- Fintech
- Islamic Finance
- Halal Investing
- Sharia-Compliant
- Buy Now Pay Later
- Investing
- Payments
- Financial Services
- Mobile Banking
- Central Asia
- Uzbekistan
website: https://imaninvest.com
---
