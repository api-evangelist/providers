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
api_count: 1
apis:
- description: Picaboo provides an API for creating photobooks, managing orders, and accessing product catalogs.
  name: Picaboo API
  slug: picaboo-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/picaboo/vendors/picaboo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/picaboo-vendors.yml
- group: other
  href: https://artifacts.apis.io/picaboo/hosts/picaboo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/picaboo-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.picaboo.com/terms/
- group: start
  title: ''
  type: SignUp
  url: https://auth.picaboo.com/signup?client_id=77fhk924ao6nc3ut64g85tfj5d&response_type=code&scope=email+openid+phone+profile&redirect_uri=https%3A%2F%2Fapp.picaboo.com%2FServerYB%2FStore%2FAccountDetail.ashx&state=https%3A%2F%2Fwww.picaboo.com%2F
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.picaboo.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.picaboo.com/pricing/
- group: auth
  href: https://artifacts.apis.io/picaboo/security/picaboo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picaboo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.picaboo.com/
- group: commercial
  href: https://artifacts.apis.io/picaboo/terms/picaboo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/picaboo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/picaboo/privacy/picaboo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/picaboo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/picaboo/eligibility/picaboo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/picaboo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/picaboo/data-license/picaboo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/picaboo-data-license.yml
coverage:
  checked: '2026-10-22'
  detail: Main website is a WordPress site with JavaScript‑rendered content, no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://www.picaboo.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-22'
description: Picaboo provides an online platform for creating and ordering custom photobooks, prints, and photo gifts. Users can upload photos, design layouts with templates, and purchase high‑quality printed products. The service targets both consumers and professional photographers, offering tools for photo management, sharing, and e‑commerce integration. Picaboo emphasizes ease of use, fast turnaround, and a variety of product options, positioning itself as a leading digital photo‑book and print provider.
image: https://www.picaboo.com/wp-content/uploads/Today.png
layout: provider
modified: '2026-10-22'
name: Picaboo
nav: Providers
network: true
overview: 'Picaboo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photos, Printing, E-Commerce, and Software-as-a-Service.


  Picaboo''s developer surface includes signup flow, pricing, and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.67
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/picaboo/picaboo-2026-11-03T141233.png
security:
- kind: domain-security
  name: Picaboo Domain Security
  slug: picaboo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: picaboo
tags:
- Company
- Photos
- Printing
- E-Commerce
- Software-as-a-Service
website: https://www.picaboo.com/
---
