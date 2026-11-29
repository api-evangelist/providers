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
  - '{''url'': ''https://fivestars.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.sumup.com/en-us/loyalty-program/ — a different registrable domain (fivestars.com -> sumup.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 3
common:
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/sumup/
- group: auth
  href: https://artifacts.apis.io/fivestars/security/fivestars-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fivestars-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fivestars.com
- group: build
  href: https://artifacts.apis.io/fivestars/packages/fivestars-packages.yml
  title: ''
  type: Packages
  url: packages/fivestars-packages.yml
- group: build
  href: https://artifacts.apis.io/fivestars/packages/fivestars-packages.yml
  title: ''
  type: SDKs
  url: packages/fivestars-packages.yml
- group: design
  href: https://artifacts.apis.io/fivestars/lifecycle/fivestars-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fivestars-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fivestars.com
- group: agent
  href: https://artifacts.apis.io/fivestars/llms/fivestars-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fivestars-llms.txt
- group: commercial
  href: https://artifacts.apis.io/fivestars/plans/fivestars-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fivestars-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fivestars/rate-limits/fivestars-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fivestars-rate-limits.yml
- group: operate
  title: ''
  type: Support
  url: https://help.fivestars.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fivestars
- group: start
  title: ''
  type: Login
  url: https://dashboard.fivestars.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fsweb.fivestars.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fsweb.fivestars.com/privacy/
coverage:
  checked: '2026-08-13'
  detail: Fivestars was fully absorbed into SumUp — fivestars.com 301s to sumup.com/en-us/loyalty-program/, api.fivestars.com resolves through SumUp's edge but 404s on every spec and .well-known path, developers.fivestars.com and docs.fivestars.com do not resolve, and the Wayback Machine holds no capture of a Fivestars developer portal at any point.
  evidence:
  - status: 301
    url: https://fivestars.com/
  - status: 404
    url: https://api.fivestars.com/openapi.json
  - status: 404
    url: https://www.fivestars.com/developers
  - status: 200
    url: https://status.fivestars.com/api/v2/summary.json
  reason: defunct
  state: none
created: '2026-07-17'
description: Fivestars was a customer loyalty, rewards, and payments platform for small and mid-sized brick-and-mortar merchants, founded in 2010 and headquartered in San Francisco. It combined an automated marketing engine, a customer loyalty and rewards program, and integrated card payments so local businesses could turn one-time shoppers into repeat customers. Fivestars was backed by Lightspeed Venture Partners, Menlo Ventures, and Y Combinator. The company was acquired by SumUp in 2021 and its product has since been folded into SumUp Connect (SumUp Loyalty); fivestars.com now redirects to SumUp's loyalty program. Fivestars publishes no public API, no developer portal and no machine-readable contract — api.fivestars.com resolves but returns 404 on every spec and well-known path, and developers.fivestars.com does not resolve. Fivestars-branded surfaces that remain live include the marketing site, merchant dashboard, help center and a public status page, plus one first-party iOS library
  (TapiSDK) for legacy cPay terminal integrators. This profile is retained in the API Evangelist network as a historical company record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fivestars.png
layout: provider
modified: '2026-08-13'
name: Fivestars
nav: Providers
network: true
overview: 'Fivestars is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Loyalty, Rewards, Payments, and Point-of-Sale.


  Fivestars'' developer surface includes support and 14 more developer resources.'
plans:
- name: Fivestars Plans Pricing
  plan_count: 0
  slug: fivestars-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Fivestars Rate Limits
  slug: fivestars-rate-limits
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    base: 15.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.35
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.9
    discoverability: 48.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fivestars/fivestars-2026-07-25T214648.png
security:
- kind: domain-security
  name: Fivestars Domain Security
  slug: fivestars-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fivestars
tags:
- Company
- Loyalty
- Rewards
- Payments
- Point-of-Sale
- Customer Engagement
- Marketing
- Small Business
- Loyalty & Incentives
website: https://fivestars.com
---
