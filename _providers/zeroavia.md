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
  href: https://artifacts.apis.io/zeroavia/security/zeroavia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeroavia-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zeroavia/llms/zeroavia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zeroavia-llms.txt
- group: company
  title: ''
  type: Website
  url: https://zeroavia.com/
- group: company
  title: ''
  type: Blog
  url: https://zeroavia.com/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://zeroavia.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://zeroavia.com/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://zeroavia.com/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zeroavia.com/tc/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zeroavia.com/zeroavia-general-privacy-notice/
- group: company
  title: ''
  type: Careers
  url: https://careers.zeroavia.com/
- group: other
  title: ''
  type: MediaKit
  url: https://zeroavia.com/media-kit/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zeroavia
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/zeroavia_stock/
coverage:
  checked: '2026-08-05'
  detail: ZeroAvia sells certified hydrogen-electric aerospace hardware — powertrains, fuel cell stacks and airport refuelling equipment — and its WordPress page sitemap lists no developer, docs or API page at all; api., docs., developer. and developers.zeroavia.com do not resolve in DNS, and there is no ZeroAvia GitHub organization.
  evidence:
  - status: 404
    url: https://zeroavia.com/openapi.json
  - status: 404
    url: https://zeroavia.com/.well-known/agent-card.json
  - status: 404
    url: https://zeroavia.com/llms.txt
  - status: 200
    url: https://zeroavia.com/page-sitemap.xml
  - status: 404
    url: https://api.github.com/orgs/zeroavia
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: ZeroAvia is a UK/US hydrogen-electric aviation company founded in 2017 by Valery Miftakhov, developing hydrogen fuel cell and electric propulsion systems for commercial aircraft. Its powertrain line runs from the ZA600 (600kW, 10-20 seat regional turboprops) through the ZA2000 (2-5MW, 40-80 seat turboprops) to the ZA2000 RJ (5MW+, up to 90 seat regional jets), alongside a component business selling electric propulsion systems, inverters, electric motors and HTPEM/SuperStack fuel cell stacks to other clean-aviation manufacturers, plus a hydrogen airport refuelling ecosystem of electrolyzers, mobile refuelers and LH2 development. It operates from Cotswold Airport in Kemble, UK and from Everett, Washington, and holds FAA and CAA experimental certificates for its flight-test aircraft. ZeroAvia sells certified aerospace hardware to airframers, airlines, lessors and defense customers; it publishes no public developer API, SDK or developer portal.
image: https://zeroavia.com/wp-content/themes/zero-avia5/images/zeroavia-logo.svg
layout: provider
modified: '2026-08-05'
name: ZeroAvia
nav: Providers
network: true
overview: 'ZeroAvia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aviation, Aerospace, Hydrogen, and Fuel Cells.


  ZeroAvia''s developer surface includes engineering blog, support, FAQ, and 10 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.28
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zeroavia/zeroavia-2026-09-02T171640.png
security:
- kind: domain-security
  name: ZeroAvia Domain Security
  slug: zeroavia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zeroavia
tags:
- Company
- Aviation
- Aerospace
- Hydrogen
- Fuel Cells
- Electric Propulsion
- Clean Energy
- Manufacturing
- Defense
website: https://zeroavia.com/
---
