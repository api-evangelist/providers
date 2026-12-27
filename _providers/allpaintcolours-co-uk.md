---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Paint colour data, matching, pricing, palettes, trends and rankings.
  name: All Paint Colours API
  slug: all-paint-colours-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/allpaintcolours-co-uk/plans/allpaintcolours-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allpaintcolours-co-uk-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/allpaintcolours-co-uk/authentication/allpaintcolours-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allpaintcolours-co-uk-authentication.yml
- group: design
  href: https://artifacts.apis.io/allpaintcolours-co-uk/conformance/allpaintcolours-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allpaintcolours-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/allpaintcolours-co-uk/llms/allpaintcolours-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allpaintcolours-co-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/allpaintcolours-co-uk/hosts/allpaintcolours-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/allpaintcolours-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/allpaintcolours-co-uk/vendors/allpaintcolours-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/allpaintcolours-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/allpaintcolours-co-uk/security/allpaintcolours-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allpaintcolours-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://allpaintcolours.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://allpaintcolours.co.uk/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://allpaintcolours.co.uk/api/v2/docs
- group: docs
  title: ''
  type: APIReference
  url: https://allpaintcolours.co.uk/api/v2/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://allpaintcolours.co.uk/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://allpaintcolours.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allpaintcolours.co.uk/privacy/
- group: commercial
  href: https://artifacts.apis.io/allpaintcolours-co-uk/terms/allpaintcolours-co-uk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allpaintcolours-co-uk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/allpaintcolours-co-uk/privacy/allpaintcolours-co-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allpaintcolours-co-uk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/allpaintcolours-co-uk/eligibility/allpaintcolours-co-uk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/allpaintcolours-co-uk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/allpaintcolours-co-uk/ai-preferences/allpaintcolours-co-uk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/allpaintcolours-co-uk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/allpaintcolours-co-uk/data-license/allpaintcolours-co-uk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/allpaintcolours-co-uk-data-license.yml
created: '2026-11-01'
description: All Paint Colours provides a searchable database of every paint colour from major UK manufacturers, offering cross‑brand colour matching using CIEDE2000. The site helps users compare shades, plan renovations, and integrates with AI tools like Claude and ChatGPT to suggest matching paints and cost estimates. It is free to try and includes a developer portal for API access.
image: https://allpaintcolours.co.uk/og/default.png
layout: provider
modified: '2026-11-01'
name: All Paint Colours
nav: Providers
network: true
overview: 'All Paint Colours is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Paint, Colour, United Kingdom, and Home Renovation.


  All Paint Colours'' developer surface includes authentication, documentation, API reference, pricing, and 15 more developer resources.'
plans:
- name: All Paint Colours Plans Pricing
  plan_count: 3
  slug: allpaintcolours-co-uk-plans-pricing
random_paper: 32
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 27.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.32
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/allpaintcolours-co-uk/allpaintcolours-co-uk-2026-12-08T192001.png
security:
- kind: authentication
  name: All Paint Colours Authentication
  slug: allpaintcolours-co-uk-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: All Paint Colours Domain Security
  slug: allpaintcolours-co-uk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: allpaintcolours-co-uk
tags:
- Paint
- Colour
- United Kingdom
- Home Renovation
website: https://allpaintcolours.co.uk/
---
