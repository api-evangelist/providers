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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.mojiworks.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mojiworks.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mojiworks.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: mailto:hello@mojiworks.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mojiworks
- group: other
  title: ''
  type: AIEthicsPolicy
  url: https://www.mojiworks.com/ai-ethics
- group: auth
  href: https://artifacts.apis.io/mojiworks/security/mojiworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mojiworks-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mojiworks/well-known/mojiworks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mojiworks-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/mojiworks/terms/mojiworks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mojiworks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mojiworks/privacy/mojiworks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mojiworks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mojiworks/eligibility/mojiworks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mojiworks-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mojiworks/data-license/mojiworks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mojiworks-data-license.yml
created: '2026-07-17'
description: Mojiworks is a UK-based social games studio, backed by Balderton Capital, that is pioneering a game genre it calls MuGC (Multi-User Generative Creation) — living, collaborative worlds that communities and AI systems build together. Its released titles include Ready Chef Go, Trivia Party, Chef Showdown and Hatch Cats, and it is building its first MuGC world as a persistent, community-shaped city. The company publishes a public AI Ethics Policy committing to licensed training data, environmental accountability, human oversight and content-safety controls. Mojiworks does not currently expose a public developer platform, API, or SDK; this profile is maintained in the API Evangelist network as a company record and enrichment lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mojiworks.png
layout: provider
modified: '2026-07-20'
name: mojiworks
nav: Providers
network: true
overview: 'mojiworks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Games, Gaming, Social Games, and Artificial Intelligence.


  mojiworks'' developer surface includes support and 11 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mojiworks/mojiworks-2026-08-07T184049.png
security:
- kind: domain-security
  name: mojiworks Domain Security
  slug: mojiworks-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mojiworks
tags:
- Company
- Games
- Gaming
- Social Games
- Artificial Intelligence
- Generative AI
- Entertainment
- Consumer
website: https://www.mojiworks.com/
---
