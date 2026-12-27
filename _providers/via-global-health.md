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
  href: https://artifacts.apis.io/via-global-health/security/via-global-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/via-global-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/via-global-health/llms/via-global-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/via-global-health-llms.txt
- group: company
  title: ''
  type: Website
  url: https://viaglobalhealth.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viaglobalhealth.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://viaglobalhealth.com/contact
- group: company
  title: ''
  type: About
  url: https://viaglobalhealth.com/about
- group: other
  href: https://artifacts.apis.io/via-global-health/privacy/via-global-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/via-global-health-privacy-policy.yml
created: '2026-07-17'
description: Via Global Health (VIA Global Health) is a medical equipment and pharmaceutical supplier serving distributors, healthcare providers, and NGOs across Africa, Asia, and Latin America. The company sources quality diagnostic equipment, surgical instruments, maternal and reproductive health devices, infection control and sterilization equipment, cold chain and laboratory supplies, and pharmaceutical-grade consumables from vetted manufacturers, and handles logistics, compliance, and last-mile delivery for low-resource health settings. Buyers request USD-priced quotes on any product page and receive a response within 24 hours, guided by an AI assistant named Amara. It is a quote-and-fulfillment marketplace with no publicly documented developer API surface; a private, robots-disallowed /api/* backs the storefront only. Backed by 500 Global.
image: https://via-global-health-ai-enabled.replit.app/opengraph.jpg
layout: provider
modified: '2026-07-21'
name: Via Global Health
nav: Providers
network: true
overview: 'Via Global Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Medical Devices, Medical Equipment, and Healthcare.


  Via Global Health''s developer surface includes support and 6 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.08
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 8.1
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
screenshot: https://apis.io/screenshots/via-global-health/via-global-health-2026-09-02T165834.png
security:
- kind: domain-security
  name: Via Global Health Domain Security
  slug: via-global-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: via-global-health
tags:
- Company
- Health
- Medical Devices
- Medical Equipment
- Healthcare
- Pharmaceuticals
- Supply Chain
- Global Health
- Africa
- E-Commerce
website: https://viaglobalhealth.com
---
