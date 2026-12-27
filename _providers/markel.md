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
  href: https://artifacts.apis.io/markel/security/markel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/markel-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/markel-group
- group: company
  title: ''
  type: Website
  url: https://www.markel.com
- group: start
  title: ''
  type: AgentLogin
  url: https://www.markel.com/us/agents
- group: operate
  title: ''
  type: ContactUs
  url: https://www.markel.com/us/about/contact-us
created: '2026-03-21'
description: Markel provides specialty insurance coverage and creates seamless solutions across multiple types of insurance risks for the US market and around the globe. Markel is a Fortune 500 insurance company with operations spanning property, casualty, and specialty lines for businesses and individuals.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/markel.png
layout: provider
modified: '2026-04-28'
name: Markel
nav: Providers
network: true
overview: Markel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Insurance, and Specialty Insurance.
press:
- date: ''
  title: Markel International Launches AI Center and Appoints Head ...
  url: https://news.ambest.com/newscontent.aspx?refnum=273200&altsrc=23
- date: ''
  title: Markel Canada Partners with hyperexponential to Build AI ...
  url: https://www.businesswire.com/news/home/20260512062496/en/Markel-Canada-Partners-with-hyperexponential-to-Build-AI-Native-Underwriting-Environment
- date: ''
  title: Markel International launches AI Centre of Enablement ...
  url: https://www.prnewswire.com/news-releases/markel-international-launches-ai-centre-of-enablement-with-appointment-of-head-of-ai-302711411.html
- date: ''
  title: Jump, Markel launch AI collaboration - Business Insurance
  url: https://www.businessinsurance.com/jump-markel-launch-ai-collaboration/
- date: ''
  title: Halo ai and Markel Launch the Next Generation of Equine ...
  url: https://finance.yahoo.com/news/halo-ai-markel-launch-next-150300788.html
random_paper: 36
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.74
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 1.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/markel/markel-2026-06-20T184949.png
security:
- kind: domain-security
  name: Markel Domain Security
  slug: markel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: markel
tags:
- Fortune 500
- Insurance
- Specialty Insurance
website: https://www.markel.com
---
