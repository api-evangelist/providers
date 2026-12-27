---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 11.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Harbinger Agentic Access
  operation_count: 22
  slug: harbinger-agentic-access
  summary_line: 22 operations
api_count: 1
apis:
- description: 'The public WordPress REST API (wp-json) of the Harbinger website at harbingermotors.com: the route index of the site''s content management system, catalogued as one site surface rather than as separate'
  name: Harbinger Website (WordPress REST)
  slug: harbingermotors-com-website-wordpress-rest
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://harbingermotors.com/
- group: company
  title: ''
  type: About
  url: https://harbingermotors.com/our-company/
- group: company
  title: ''
  type: Blog
  url: https://harbingermotors.com/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://harbingermotors.com/feed/
- group: other
  title: ''
  type: Products
  url: https://harbingermotors.com/our-products/
- group: other
  title: ''
  type: Technology
  url: https://harbingermotors.com/technology/
- group: other
  title: ''
  type: Downloads
  url: https://harbingermotors.com/downloads/
- group: operate
  title: ''
  type: Support
  url: https://harbingermotors.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://harbingermotors.com/careers/
- group: company
  title: ''
  type: Partners
  url: https://harbingermotors.com/dealers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://harbingermotors.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harbingermotors.com/legal/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/harbingermotors
- group: company
  title: ''
  type: Twitter
  url: https://x.com/harbingermotors
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@harbingermotors
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/harbingermotorsinc/
- group: auth
  href: https://artifacts.apis.io/harbinger/authentication/harbinger-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harbinger-authentication.yml
- group: design
  href: https://artifacts.apis.io/harbinger/errors/harbinger-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/harbinger-problem-types.yml
- group: design
  href: https://artifacts.apis.io/harbinger/conventions/harbinger-conventions.yml
  title: ''
  type: Conventions
  url: conventions/harbinger-conventions.yml
- group: design
  href: https://artifacts.apis.io/harbinger/data-model/harbinger-data-model.yml
  title: ''
  type: DataModel
  url: data-model/harbinger-data-model.yml
- group: design
  href: https://artifacts.apis.io/harbinger/conformance/harbinger-conformance.yml
  title: ''
  type: Conformance
  url: conformance/harbinger-conformance.yml
- group: design
  href: https://artifacts.apis.io/harbinger/lifecycle/harbinger-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/harbinger-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/harbinger/rate-limits/harbinger-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/harbinger-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/harbinger/plans/harbinger-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harbinger-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/harbinger/packages/harbinger-packages.yml
  title: ''
  type: Packages
  url: packages/harbinger-packages.yml
- group: agent
  href: https://artifacts.apis.io/harbinger/llms/harbinger-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harbinger-llms.txt
- group: build
  href: https://artifacts.apis.io/harbinger/mcp/harbinger-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/harbinger-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/harbinger/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/harbinger/examples/harbinger-examples.yml
  title: ''
  type: Examples
  url: examples/harbinger-examples.yml
- group: agent
  href: https://artifacts.apis.io/harbinger/agentic-access/harbinger-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/harbinger-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/harbinger/security/harbinger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harbinger-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/harbinger/terms/harbinger-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/harbinger-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/harbinger/privacy/harbinger-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/harbinger-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/harbinger/eligibility/harbinger-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/harbinger-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/harbinger/ai-preferences/harbinger-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/harbinger-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/harbinger/data-license/harbinger-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/harbinger-data-license.yml
created: '2026-08-22'
description: Harbinger (Harbinger Motors Inc.) is an American commercial-vehicle manufacturer founded in July 2021 and headquartered in Garden Grove, California. It builds a purpose-designed medium-duty platform — Class 4-6 stripped chassis in all-electric and plug-in hybrid range-extended configurations, the HC Series low-cab-forward cab chassis, the Sevna cab chassis and a step van — around in-house motors, battery packs, power electronics and vehicle software, and sells into last-mile delivery, work-truck, mobile-healthcare, RV and motorhome, and government fleets. Its Harbinger Industria line packages the same drivetrain as off-grid and jobsite power systems. The company has announced serial production of an American-made medium-duty EV, a $160 million Series C co-led by FedEx, Capricorn and THOR Industries, the acquisition of autonomous-driving company Phantom AI alongside a ZF licensing agreement, and a robotics partnership with American Rheinmetall. Harbinger is a vehicle manufacturer
  rather than a software vendor, and publishes no developer program, no developer portal, no API documentation, no SDKs and no partner API. The only machine-readable interface it exposes to the public is the WordPress REST content API behind harbingermotors.com, which is captured here for discovery purposes and is anonymously readable but read-only.
image: https://harbingermotors.com/wp-content/uploads/2025/02/cropped-Harbinger-Bird-02-192x192.png
layout: provider
modified: '2026-08-22'
name: Harbinger
nav: Providers
network: true
overview: 'Harbinger is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Electric Vehicles, Commercial Vehicles, and Medium Duty Trucks.


  Harbinger''s developer surface includes engineering blog, support, YouTube channel, authentication, code examples, and 31 more developer resources.'
plans:
- name: Harbinger Plans Pricing
  plan_count: 0
  slug: harbinger-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Harbinger Rate Limits
  slug: harbinger-rate-limits
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 13.2
      score: 16.7
      weight: 0.15
    base: 21.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.76
  coverage:
    artifact_dirs: 26
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 7.8
    developer_ergonomics: 29.7
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 21.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harbinger/harbinger-2026-09-02T145704.png
security:
- kind: authentication
  name: Harbinger Authentication
  slug: harbinger-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Harbinger Domain Security
  slug: harbinger-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Browse the Harbinger Motors product lineup and events
  slug: harbinger-browse-product-lineup
  url: https://artifacts.apis.io/harbinger/skills/harbinger-browse-product-lineup.md
- name: Read the Harbinger Motors newsroom
  slug: harbinger-read-newsroom
  url: https://artifacts.apis.io/harbinger/skills/harbinger-read-newsroom.md
slug: harbinger
tags:
- Company
- Automotive
- Electric Vehicles
- Commercial Vehicles
- Medium Duty Trucks
- Manufacturing
- Fleet Management
- Transportation
- Logistics
- Energy Storage
website: https://harbingermotors.com/
---
