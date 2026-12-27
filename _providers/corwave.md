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
- group: commercial
  href: https://artifacts.apis.io/corwave/plans/corwave-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corwave-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/corwave/rate-limits/corwave-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corwave-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.corwave.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.corwave.com/contact/
- group: commercial
  title: Legal Notice
  type: TermsOfService
  url: https://www.corwave.com/legal-notice/
- group: company
  title: ''
  type: Press
  url: https://www.corwave.com/press/
- group: company
  title: ''
  type: Careers
  url: https://www.corwave.com/application/careers/
- group: other
  title: Scientific Communication
  type: Research
  url: https://www.corwave.com/scientific-communication/
- group: other
  title: Forge Global — CorWave stock
  type: SecondaryMarket
  url: https://forgeglobal.com/corwave_stock/
- group: agent
  href: https://artifacts.apis.io/corwave/llms/corwave-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corwave-llms.txt
- group: auth
  href: https://artifacts.apis.io/corwave/security/corwave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corwave-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/corwave/terms/corwave-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corwave-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/corwave/data-license/corwave-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corwave-data-license.yml
coverage:
  checked: '2026-08-11'
  detail: CorWave SA manufactures implantable wave-membrane heart pumps — the CorWave LVAS and Nemo, still investigational devices — so its product is hardware in a patient's chest, not software; its 18-URL sitemap contains no developer, API, or pricing page and every api/developer/docs/portal subdomain of corwave.com is NXDOMAIN.
  evidence:
  - status: 200
    url: https://www.corwave.com/
  - status: 200
    url: https://www.corwave.com/page-sitemap.xml
  - status: 404
    url: https://www.corwave.com/openapi.json
  - status: 404
    url: https://www.corwave.com/api-docs
  - status: 404
    url: https://www.corwave.com/graphql
  - status: 404
    url: https://www.corwave.com/.well-known/agent-card.json
  - status: 404
    url: https://www.corwave.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-11'
description: CorWave SA is a French clinical-stage medical device company, incorporated in 2012 by the startup studio MD Start and headquartered in Clichy, France, that develops implantable cardiac assist pumps for patients with advanced heart failure. Its patented wave membrane technology — a biomimetic polymer membrane driven by an electromagnetic actuator, inspired by the undulating movement of marine animals — produces truly pulsatile, physiological blood flow, differentiating the CorWave LVAS and Nemo pumps from commercially available rotary-pump LVADs. The company has raised more than EUR 80 million, operates an urban manufacturing facility in Clichy, employs more than 90 people, and announced the first in-human implantation of its Left Ventricular Assist System in 2025. CorWave LVAS remains an investigational device and is not approved for commercial use in any country. CorWave publishes no public API, SDK, developer portal, or machine-readable specification.
image: https://www.corwave.com/wp-content/uploads/2018/10/opengraph.jpg
layout: provider
modified: '2026-08-11'
name: CorWave
nav: Providers
network: true
overview: CorWave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Health, Cardiology, and Heart Failure.
plans:
- name: CorWave Plans Pricing
  plan_count: 0
  slug: corwave-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: CorWave Rate Limits
  slug: corwave-rate-limits
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 8.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corwave/corwave-2026-09-02T145150.png
security:
- kind: domain-security
  name: CorWave Domain Security
  slug: corwave-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: corwave
tags:
- Company
- Medical Devices
- Health
- Cardiology
- Heart Failure
- Implantable Devices
- Medical Technology
- France
- Clinical Stage
website: https://www.corwave.com/
---
