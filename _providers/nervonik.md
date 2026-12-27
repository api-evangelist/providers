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
  href: https://artifacts.apis.io/nervonik/security/nervonik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nervonik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nervonik.com/
- group: company
  title: ''
  type: Blog
  url: https://nervonik.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://nervonik.com/blog/feed/
- group: operate
  title: ''
  type: Support
  url: https://nervonik.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nervonik.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nervonik-inc/
- group: other
  title: ''
  type: Team
  url: https://nervonik.com/team/
- group: agent
  href: https://artifacts.apis.io/nervonik/llms/nervonik-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nervonik-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nervonik/plans/nervonik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nervonik-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nervonik/rate-limits/nervonik-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nervonik-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/nervonik/privacy/nervonik-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nervonik-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: Nervonik's product is a physical implantable peripheral nerve stimulation device that its own site states is still under development and not FDA-cleared; the only host it operates, nervonik.com, is a five-page WordPress marketing site whose sole machine-readable output is a Yoast-generated llms.txt indexing team and news pages.
  evidence:
  - status: 200
    url: https://nervonik.com/llms.txt
  - status: 404
    url: https://nervonik.com/openapi.json
  - status: 404
    url: https://nervonik.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/nervonik
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: Nervonik, Inc. is a clinical-stage medical device company in Los Angeles, California, founded in 2020 by CEO Aydin Babakhani, developing miniaturized peripheral nerve stimulation (PNS) neuromodulation implants for chronic neuropathic pain in high-motion anatomy. Its platform pairs proprietary wireless power delivery and miniaturized implantable leads with integrated sensing circuitry that records evoked compound action potentials (ECAPs) and other biomarkers, enabling closed-loop, patient-specific stimulation as an opioid-free alternative to spinal cord stimulators and pharmacological therapy. The company completed a first-in-human feasibility study and closed an oversubscribed $52.5M Series B in April 2026 led by Amzak Health, after a $13M Series A in March 2025. Nervonik publishes no developer program, public API, SDK, or machine-readable API contract; its public web surface is a WordPress marketing and investor-relations site.
image: https://nervonik.com/wp-content/uploads/2026/01/Nervonik-Featured-1-80.jpg
layout: provider
modified: '2026-08-26'
name: Nervonik
nav: Providers
network: true
overview: 'Nervonik is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Neuromodulation, Neurotechnology, and Health.


  Nervonik''s developer surface includes engineering blog, support, and 10 more developer resources.'
plans:
- name: Nervonik Plans Pricing
  plan_count: 0
  slug: nervonik-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Nervonik Rate Limits
  slug: nervonik-rate-limits
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nervonik/nervonik-2026-09-02T150733.png
security:
- kind: domain-security
  name: Nervonik Domain Security
  slug: nervonik-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: nervonik
tags:
- Company
- Medical Devices
- Neuromodulation
- Neurotechnology
- Health
- Chronic Pain
- Implantable Devices
- Clinical Stage
- Medical Technology
website: https://nervonik.com/
---
