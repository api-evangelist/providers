---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 2
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://aaru.com/use-cases/product-innovation
- group: commercial
  href: https://artifacts.apis.io/aaru/plans/aaru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aaru-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/aaru/security/aaru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aaru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aaru.com/
- group: company
  title: ''
  type: About
  url: https://aaru.com/about
- group: start
  title: ''
  type: Login
  url: https://account.aaru.com
- group: operate
  title: ''
  type: Support
  url: https://aaru.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aaru.com/policies/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://aaru.com/policies/cookies
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://aaru.com/policies/data-processing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aaru-ai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/aaruhq
- group: other
  href: https://artifacts.apis.io/aaru/privacy/aaru-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aaru-privacy-policy.yml
created: '2026-07-17'
description: Aaru is an AI synthetic-research and prediction company based in New York City, founded in 2024 by Cam Fink, Ned Koh, and John Kessler. Aaru builds multi-agent simulation software that generates thousands of AI agents from public and proprietary behavioral data to model how individuals, groups, and entire populations will respond to future events, products, policies, and messaging. Its platform (marketed as Lumen) replaces traditional survey-based market research and polling with measurable-outcome simulation, covering price-sensitivity analysis, voter-behavior prediction, and disaster-communication testing. Customers include Accenture, EY, Interpublic Group, and political campaigns; the company raised a Series A at a roughly $1B headline valuation in December 2025, with backing from General Catalyst, Redpoint Ventures, Felicis, Abstract Ventures, and others. Aaru currently exposes no public developer API; this profile tracks its identity and web surface in the API Evangelist
  network.
image: https://aaru.com/assets/og-image.png
layout: provider
modified: '2026-07-17'
name: Aaru
nav: Providers
network: true
overview: 'Aaru is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Predictions, Simulation, and Synthetic Research.


  Aaru''s developer surface includes pricing, support, and 11 more developer resources.'
plans:
- name: Aaru Plans Pricing
  plan_count: 0
  slug: aaru-plans-pricing
random_paper: 9
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 15.1
      score: 3.6
      weight: 0.15
    base: 12.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.44
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.8
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aaru/aaru-2026-07-25T181321.png
security:
- kind: domain-security
  name: Aaru Domain Security
  slug: aaru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aaru
tags:
- Company
- Artificial Intelligence
- Predictions
- Simulation
- Synthetic Research
- Market Research
- Agent-Based Modeling
- Polling
website: https://aaru.com/
---
