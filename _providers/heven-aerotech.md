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
  href: https://artifacts.apis.io/heven-aerotech/security/heven-aerotech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heven-aerotech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hevenaerotech.com/
- group: company
  title: ''
  type: Blog
  url: https://hevenaerotech.com/resources/?tab=blogs
- group: company
  title: ''
  type: BlogRSS
  url: https://hevenaerotech.com/feed/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hevenaerotech.com/wp-content/uploads/2026/08/Website-Terms-of-Use-Accessibility-Policy-Aug-26.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hevenaerotech.com/wp-content/uploads/2026/05/Privacy-Policy_HAI-13MAY26-5.pdf
- group: operate
  title: ''
  type: Contact
  url: https://hevenaerotech.com/contact-us/
- group: company
  title: ''
  type: About
  url: https://hevenaerotech.com/company/
- group: company
  title: ''
  type: Careers
  url: https://hevenaerotech.com/work-with-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hevenaerotech/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Hevenaerotech
- group: design
  href: https://artifacts.apis.io/heven-aerotech/conformance/heven-aerotech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heven-aerotech-conformance.yml
- group: auth
  href: https://artifacts.apis.io/heven-aerotech/conformance/heven-aerotech-conformance.yml
  title: ''
  type: Compliance
  url: conformance/heven-aerotech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heven-aerotech/llms/heven-aerotech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heven-aerotech-llms.txt
- group: commercial
  href: https://artifacts.apis.io/heven-aerotech/plans/heven-aerotech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heven-aerotech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/heven-aerotech/rate-limits/heven-aerotech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/heven-aerotech-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/heven-aerotech/terms/heven-aerotech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/heven-aerotech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/heven-aerotech/privacy/heven-aerotech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/heven-aerotech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/heven-aerotech/eligibility/heven-aerotech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/heven-aerotech-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/heven-aerotech/ai-preferences/heven-aerotech-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/heven-aerotech-ai-preferences.yml
coverage:
  checked: '2026-08-22'
  detail: 'Heven AeroTech is an aerospace hardware manufacturer whose product is the airframe: its entire web presence is a 15-page WordPress marketing site whose only machine-readable endpoint is the CMS''s own /wp-json/, with no api./docs./developer./portal. subdomain resolving in DNS and no /developers/, /api/ or /docs page in its sitemap.'
  evidence:
  - status: 404
    url: https://hevenaerotech.com/openapi.json
  - status: 404
    url: https://hevenaerotech.com/.well-known/agent-card.json
  - status: 404
    url: https://hevenaerotech.com/developers/
  - status: 200
    url: https://hevenaerotech.com/sitemap_index.xml
  - status: 200
    url: https://hevenaerotech.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-08-22'
description: 'Heven AeroTech (formerly Heven Drones) is a Dulles, Virginia headquartered manufacturer of hydrogen fuel-cell powered, runway-independent unmanned aircraft systems built for defense, national security and public safety missions. Founded in 2019, the company designs its own hydrogen propulsion stack and ships six named airframes — Raider, Z1, H2D55, Refueler, Atlas and Urban X — marketed on multi-hour endurance, low thermal and acoustic signature, and rapid payload and hydrogen-tank swaps. The Z1 is listed as a Blue UAS Select platform and the H2D55, Raider and Z1 are advertised as NDAA compliant. Heven operates sites in Dulles VA, Bingen WA, Mevo Carmel Israel and Mumbai India, and raised a $100M Series B led by IonQ. Heven AeroTech is a hardware manufacturer: it publishes no public developer program, API, SDK or machine-readable contract.'
image: https://hevenaerotech.com/wp-content/uploads/2026/08/favicon-512x512-1.png
layout: provider
modified: '2026-08-22'
name: Heven AeroTech
nav: Providers
network: true
overview: 'Heven AeroTech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, Unmanned Aerial Systems, Aerospace, and Defense.


  Heven AeroTech''s developer surface includes engineering blog, YouTube channel, and 18 more developer resources.'
plans:
- name: Heven AeroTech Plans Pricing
  plan_count: 0
  slug: heven-aerotech-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Heven AeroTech Rate Limits
  slug: heven-aerotech-rate-limits
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 13.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heven-aerotech/heven-aerotech-2026-09-02T145725.png
security:
- kind: domain-security
  name: Heven AeroTech Domain Security
  slug: heven-aerotech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: heven-aerotech
tags:
- Company
- Drones
- Unmanned Aerial Systems
- Aerospace
- Defense
- National Security
- Public Safety
- Hydrogen
- Manufacturing
- Hardware
website: https://hevenaerotech.com/
---
