---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
api_count: 1
apis:
- description: sennder offers partner-gated integration APIs that allow shippers, carriers, and TMS vendors to connect to the sennOS platform for shipment booking, dispatch, status updates, and real-time visibility.
  name: sennder Partner Integration API
  slug: partner-integration
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/sennder/plans/sennder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sennder-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sennder/rate-limits/sennder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sennder-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sennder/finops/sennder-finops.yml
  title: ''
  type: FinOps
  url: finops/sennder-finops.yml
- group: auth
  href: https://artifacts.apis.io/sennder/security/sennder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sennder-domain-security.yml
- group: company
  title: sennder Website
  type: Website
  url: https://www.sennder.com/
- group: company
  title: About sennder
  type: About
  url: https://www.sennder.com/about
- group: company
  title: News
  type: Blog
  url: https://www.sennder.com/news
- group: start
  title: For Carriers
  type: Portal
  url: https://www.sennder.com/carriers
- group: start
  title: For Shippers
  type: Portal
  url: https://www.sennder.com/shippers
- group: other
  title: sennOS Platform
  type: Product
  url: https://www.sennder.com/sennos
- group: other
  title: Sustainability
  type: Sustainability
  url: https://www.sennder.com/sustainability
- group: company
  title: Careers
  type: Careers
  url: https://www.sennder.com/careers
- group: operate
  title: Contact
  type: Contact
  url: https://www.sennder.com/contact
- group: build
  title: sennder on GitHub
  type: GitHubOrganization
  url: https://github.com/sennder
- group: build
  title: python-client-generator (OpenAPI Tooling)
  type: GitHubRepository
  url: https://github.com/sennder/python-client-generator
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/sennder/
- group: other
  title: X (Twitter)
  type: X
  url: https://x.com/sennder_europe
- group: company
  title: Instagram
  type: Instagram
  url: https://www.instagram.com/sennder_europe/
- group: company
  title: Facebook
  type: Facebook
  url: https://www.facebook.com/sennderEU
- group: learn
  title: YouTube
  type: YouTube
  url: https://www.youtube.com/@sennder
- group: other
  title: Imprint
  type: Imprint
  url: https://www.sennder.com/imprint
- group: commercial
  title: Terms and Conditions
  type: TermsOfService
  url: https://www.sennder.com/terms-and-conditions
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.sennder.com/privacy-policy
created: '2026-05-23'
description: sennder is Europe's leading digital road freight forwarder, connecting enterprise shippers with a vetted carrier network of 40,000+ small and medium-sized European carriers operating 250,000+ vehicles across 20+ European markets. Headquartered in Berlin with 20 offices across Germany, Italy, Spain, France, Poland, the Netherlands, Latvia, and Romania, sennder runs its proprietary sennOS platform covering end-to-end digital shipment lifecycle management, real-time visibility and tracking, self- service booking at fixed and market prices, and integrated carrier and shipper portals (including a driver app and shipper TMS connectors). sennder operates partner-gated integration APIs for carriers, shippers, and TMS vendors (joined via business onboarding rather than public self- service), and publishes open-source tooling on GitHub including a generator for Python httpx + Pydantic clients from OpenAPI definitions. Sustainability offerings include biofuel and electric vehicle options.
finops:
- has_sources: false
  method: generated
  name: sennder Finops
  primary_unit: ''
  service_category: API
  slug: sennder-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sennder.png
layout: provider
modified: '2026-05-23'
name: sennder
nav: Providers
network: true
overview: 'sennder is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Carrier, Digital Freight, Europe, Freight Forwarding, and Logistics.


  sennder''s developer surface includes engineering blog, developer portal, YouTube channel, and 20 more developer resources.'
plans:
- name: sennder Plans Pricing
  plan_count: 1
  slug: sennder-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: sennder Rate Limits
  slug: sennder-rate-limits
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 20.4
      score: 9.2
      weight: 0.15
    base: 15.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.19
  coverage:
    artifact_dirs: 8
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sennder/sennder-2026-06-20T193659.png
security:
- kind: domain-security
  name: sennder Domain Security
  slug: sennder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sennder
tags:
- Carrier
- Digital Freight
- Europe
- Freight Forwarding
- Logistics
- Road Freight
- Shippers
- Supply Chain
- TMS Integration
- Transportation
website: https://www.sennder.com/
---
