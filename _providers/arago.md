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
  href: https://artifacts.apis.io/arago/security/arago-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arago-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arago.inc/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arago.inc/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://www.arago.inc/#contact
- group: company
  title: ''
  type: Jobs
  url: https://jobs.ashbyhq.com/arago
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aragoinc/
- group: operate
  title: ''
  type: Contact
  url: mailto:contact@arago.inc
- group: commercial
  href: https://artifacts.apis.io/arago/terms/arago-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arago-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arago/eligibility/arago-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arago-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arago/ai-preferences/arago-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arago-ai-preferences.yml
created: '2026-07-17'
description: Arago (Arago Computing SAS) is a Paris-based deeptech semiconductor startup, founded in 2024 by Nicolas Muller, Ambroise Muller, and Eliott Sarrey, building energy-efficient AI accelerators powered by light rather than electricity. Its photonic processor, codenamed JEF, uses a proprietary multi-physics computing core that encodes values with lasers instead of thousands of transistor switches, targeting 10x to 30x reductions in energy and cost overhead for AI workloads at equivalent performance to leading GPUs. Arago pairs the hardware with a full software stack called CARLOTA, which abstracts the complexities of photonic computing and exposes a programmable interface compatible with mainstream AI frameworks such as PyTorch and TensorFlow, while remaining fabbable using standard semiconductor processes. The company operates across France, North America, and Israel, and in July 2025 raised an oversubscribed $26 million seed round co-led by Earlybird, Protagonist, and Visionaries
  Tomorrow, with backing from executives and investors tied to Apple, Arm, Nvidia, Microsoft, Amazon, Uber, PayPal, and Hugging Face. Arago was added to the API Evangelist network as a portfolio company of Earlybird; as an early-stage hardware company it does not yet publish a public developer API or OpenAPI surface.
image: https://www.arago.inc/favicon.ico
layout: provider
modified: '2026-07-18'
name: Arago
nav: Providers
network: true
overview: 'Arago is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deep Tech, Semiconductors, Photonics, and Artificial Intelligence.


  Arago''s developer surface includes signup flow and 9 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 13.2
      score: 4.7
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.95
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arago/arago-2026-08-07T161721.png
security:
- kind: domain-security
  name: Arago Domain Security
  slug: arago-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arago
tags:
- Company
- Deep Tech
- Semiconductors
- Photonics
- Artificial Intelligence
- AI Chips
- AI Accelerators
- Hardware
- Energy Efficiency
- Compute Infrastructure
website: https://www.arago.inc/
---
