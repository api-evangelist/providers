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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Aaru provides a synthetic research platform but does not expose a public developer API; the docs redirect to an OAuth sign‑in page, blocking access.
  name: Aaru API
  slug: aaru-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/aaru/well-known/aaru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aaru-well-known.yml
- group: other
  href: https://artifacts.apis.io/aaru/hosts/aaru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aaru-hosts.yml
- group: other
  href: https://artifacts.apis.io/aaru/vendors/aaru-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aaru-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.aaru.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aaru.com/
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
coverage:
  checked: '2026-12-12'
  detail: Docs at https://docs.aaru.com redirect to an OAuth sign‑in page, blocking public access to API information.
  evidence:
  - status: 200
    url: https://docs.aaru.com
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Aaru is an AI synthetic-research and prediction company based in New York City, founded in 2024 by Cam Fink, Ned Koh, and John Kessler. Aaru builds multi-agent simulation software that generates thousands of AI agents from public and proprietary behavioral data to model how individuals, groups, and entire populations will respond to future events, products, policies, and messaging. Its platform (marketed as Lumen) replaces traditional survey-based market research and polling with measurable-outcome simulation, covering price-sensitivity analysis, voter-behavior prediction, and disaster-communication testing. Customers include Accenture, EY, Interpublic Group, and political campaigns; the company raised a Series A at a roughly $1B headline valuation in December 2025, with backing from General Catalyst, Redpoint Ventures, Felicis, Abstract Ventures, and others. Aaru currently exposes no public developer API; this profile tracks its identity and web surface in the API Evangelist
  network.
image: https://aaru.com/assets/og-image.png
layout: provider
modified: '2026-07-17'
name: Aaru
nav: Providers
network: true
overview: 'Aaru is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Predictions, Simulation, and Synthetic Research.


  Aaru''s developer surface includes documentation, pricing, support, and 15 more developer resources.'
plans:
- name: Aaru Plans Pricing
  plan_count: 0
  slug: aaru-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 15.1
      score: 15.5
      weight: 0.15
    base: 16.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.23
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
