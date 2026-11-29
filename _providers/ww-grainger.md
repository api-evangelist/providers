---
access_model:
  confidence: medium
  label: Gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://api.grainger.com/swagger.json
  - https://success.procurify.com/en/articles/9001922-grainger-punchout-overview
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
- group: company
  title: ''
  type: Blog
  url: https://www.grainger.com/blog/
- group: auth
  href: https://artifacts.apis.io/ww-grainger/security/ww-grainger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ww-grainger-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wwgrainger
- group: company
  title: ''
  type: Website
  url: https://www.grainger.com
- group: design
  href: https://artifacts.apis.io/ww-grainger/conformance/ww-grainger-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ww-grainger-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ww-grainger/llms/ww-grainger-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ww-grainger-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ww-grainger/plans/ww-grainger-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ww-grainger-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ww-grainger/rate-limits/ww-grainger-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ww-grainger-rate-limits.yml
coverage:
  checked: '2026-08-28'
  detail: Grainger runs a live API gateway at api.grainger.com whose only routed documentation path, /swagger.json, answers anonymous callers with HTTP 503 "ACCESS DENIED - Log onto the Grainger Network ... through a secure VPN connection", and its eProcurement PunchOut and X12 4010 EDI credentials are issued only by a Grainger account representative over a stated 4-6 week onboarding, so no contract or reference exists outside an active customer agreement.
  evidence:
  - status: 503
    url: https://api.grainger.com/swagger.json
  - status: 503
    url: https://api.grainger.com/swagger-ui.html
  - status: 404
    url: https://api.grainger.com/openapi.json
  - status: 404
    url: https://api.grainger.com/.well-known/api-catalog
  - status: 200
    url: https://success.procurify.com/en/articles/9001922-grainger-punchout-overview
  reason: customer-only-docs
  state: gated
created: '2026-03-21'
description: 'W. W. Grainger, Inc. (NYSE: GWW) is a Fortune 500 broad-line distributor of maintenance, repair and operating (MRO) products serving businesses and institutions across North America, Japan and the United Kingdom through roughly 331 branches, 34 distribution centers and its digital channels. Its system-to-system commerce runs through eProcurement rather than a public developer program: PunchOut catalogs into Ariba, Coupa, Jaggaer, SAP, Oracle and GHX, ANSI ASC X12 4010 EDI for purchase orders, acknowledgments, ship notices and invoices, and the KeepStock inventory-management program. Grainger operates an API gateway at api.grainger.com, but its Swagger surface answers anonymous callers with an ACCESS DENIED page requiring the Grainger corporate network, and integration credentials are issued only by a Grainger account representative, so no public API contract or reference is available to evaluate.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ww-grainger.png
layout: provider
modified: '2026-10-06'
name: W. W. Grainger
nav: Providers
network: true
overview: 'W. W. Grainger is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Industrial Supply, MRO, Distribution, and B2B eCommerce.


  W. W. Grainger''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: W. W. Grainger Plans Pricing
  plan_count: 0
  slug: ww-grainger-plans-pricing
press:
- date: ''
  title: Updated March 2025 - Investor Presentation
  url: https://s1.q4cdn.com/422144722/files/doc_presentations/2025/Mar/21/2025-March_GWW-Investor-Presentation-FINAL-3-28-25.pdf
- date: ''
  title: GRAINGER REPORTS RESULTS FOR THE FIRST QUARTER ...
  url: https://pressroom.grainger.com/news/press-release-details/2025/GRAINGER-REPORTS-RESULTS-FOR-THE-FIRST-QUARTER-2025/default.aspx
- date: ''
  title: GRAINGER REPORTS RESULTS FOR THE SECOND ...
  url: https://www.prnewswire.com/news-releases/grainger-reports-results-for-the-second-quarter-2025-302519237.html
- date: ''
  title: GRAINGER REPORTS RESULTS FOR THE THIRD ...
  url: https://pressroom.grainger.com/news/press-release-details/2025/GRAINGER-REPORTS-RESULTS-FOR-THE-THIRD-QUARTER-2025/default.aspx
- date: ''
  title: Grainger expands AI in sales, marketing, and KeepStock ...
  url: https://www.digitalcommerce360.com/2026/02/04/grainger-ai-sales-marketing-keepstock-tools/
random_paper: 12
rate_limits:
- limit_count: 0
  name: W. W. Grainger Rate Limits
  slug: ww-grainger-rate-limits
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 8.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.3
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.4
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 7.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ww-grainger/ww-grainger-2026-06-20T201645.png
security:
- kind: domain-security
  name: W. W. Grainger Domain Security
  slug: ww-grainger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ww-grainger
tags:
- Fortune 500
- Industrial Supply
- MRO
- Distribution
- B2B eCommerce
- Procurement
- Supply Chain
- EDI
website: https://www.grainger.com
---
