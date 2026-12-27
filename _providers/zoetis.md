---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Zoetis Vetscan Connectivity provides bidirectional communication between veterinary practice information management systems (PIMS) and Zoetis point-of-care analyzers and reference laboratory services.
  name: Zoetis Vetscan Connectivity
  slug: vetscan-connectivity
- description: 'Zoetis Direct Integrated Ordering provides veterinary practices with an API integration for placing orders directly from practice management software. Enables streamlined procurement of animal health '
  name: Zoetis Direct Integrated Ordering
  slug: direct-integrated-ordering
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/zoetis/plans/zoetis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoetis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zoetis/rate-limits/zoetis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoetis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoetis/finops/zoetis-finops.yml
  title: ''
  type: FinOps
  url: finops/zoetis-finops.yml
- group: auth
  href: https://artifacts.apis.io/zoetis/security/zoetis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoetis-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.zoetis.com/news-and-insights/innovators-for-animals
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zoetis
- group: company
  title: ''
  type: Website
  url: https://www.zoetis.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.zoetisdiagnostics.com
- group: operate
  title: ''
  type: Contact
  url: https://www.zoetis.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoetis.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/zoetis/privacy/zoetis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zoetis-privacy-policy.yml
created: '2026-05-03'
description: Zoetis is the world's leading animal health company, dedicated to discovering, developing, manufacturing, and commercializing medicines, vaccines, diagnostics, and technologies for animals. The company operates in over 100 countries and provides digital connectivity solutions that integrate veterinary diagnostics, reference laboratory services, and practice management systems through the Vetscan platform, enabling bidirectional communication between point-of-care analyzers and veterinary practice information management systems (PIMS).
finops:
- has_sources: false
  method: generated
  name: Zoetis Finops
  primary_unit: request
  service_category: API
  slug: zoetis-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoetis.png
layout: provider
modified: '2026-05-03'
name: Zoetis
nav: Providers
network: true
overview: 'Zoetis is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Animal Health, Veterinary, Diagnostics, and Life Sciences.


  Zoetis'' developer surface includes engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Zoetis Plans Pricing
  plan_count: 3
  slug: zoetis-plans-pricing
press:
- date: ''
  title: Zoetis Launches AI Masses, the New AI-Powered Cytologic ...
  url: https://news.zoetis.com/press-releases/press-release-details/2025/Zoetis-Launches-AI-Masses-the-New-AI-Powered-Cytologic-Capability-for-Vetscan-Imagyst-2025-YhrB1kjmLg/default.aspx
- date: ''
  title: Veterinary
  url: https://techcyte.com/solutions/veterinary/
- date: ''
  title: 'Zoetis''s AI Strategy: Analysis of Dominance in Animal ...'
  url: https://www.klover.ai/zoetis-ai-strategy-analysis-of-dominance-in-animal-health-ai/
- date: ''
  title: Transforming drug discovery and development with ...
  url: https://www.zoetis.com/news-and-insights/blog/transforming-drug-discovery-and-development-with-generative-ai
- date: ''
  title: Zoetis announces first AI analyser update Bosses said ...
  url: https://www.facebook.com/vettimesuk/posts/zoetis-announces-first-ai-analyser-updatebosses-said-the-updates-to-the-analyser/1425086699632340/
random_paper: 30
rate_limits:
- limit_count: 5
  name: Zoetis Rate Limits
  slug: zoetis-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 11.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.92
  coverage:
    artifact_dirs: 11
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 10.9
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
screenshot: https://apis.io/screenshots/zoetis/zoetis-2026-06-20T201932.png
security:
- kind: domain-security
  name: Zoetis Domain Security
  slug: zoetis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zoetis
tags:
- Animal Health
- Veterinary
- Diagnostics
- Life Sciences
website: https://www.zoetis.com
---
