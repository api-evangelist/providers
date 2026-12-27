---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/bidwellhealth-com/plans/bidwellhealth-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bidwellhealth-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/bidwellhealth-com/llms/bidwellhealth-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bidwellhealth-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bidwellhealth-com/hosts/bidwellhealth-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bidwellhealth-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bidwellhealth-com/vendors/bidwellhealth-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bidwellhealth-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bidwellhealth.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bidwellhealth.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://bidwellhealth.com/press
- group: auth
  href: https://artifacts.apis.io/bidwellhealth-com/security/bidwellhealth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bidwellhealth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bidwellhealth.com/
- group: company
  title: ''
  type: Blog
  url: https://bidwellhealth.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://bidwellhealth.com/pricing
- group: company
  title: ''
  type: About
  url: https://bidwellhealth.com/about
- group: operate
  title: ''
  type: Contact
  url: https://bidwellhealth.com/contact
- group: commercial
  href: https://artifacts.apis.io/bidwellhealth-com/terms/bidwellhealth-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bidwellhealth-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bidwellhealth-com/privacy/bidwellhealth-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bidwellhealth-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bidwellhealth-com/eligibility/bidwellhealth-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bidwellhealth-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bidwellhealth-com/ai-preferences/bidwellhealth-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bidwellhealth-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bidwellhealth-com/data-license/bidwellhealth-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bidwellhealth-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the provider’s API host.
  evidence:
  - status: DNS error
    url: https://api.bidwellhealth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Bidwell Health is a clinician‑led online telehealth practice serving adults in eleven U.S. states. It offers cash‑pay $45 clinician visits for urinary‑tract infections, bacterial vaginosis, yeast infections, erectile dysfunction, hair loss, eyelash growth, herpes, and prescription refills, all via video or chat. The service emphasizes privacy, licensed providers, and evidence‑based care.
image: https://bidwellhealth.com/assets/og-image-11-states-20261018.png
layout: provider
modified: '2026-11-02'
name: Bidwell Health
nav: Providers
network: true
overview: 'Bidwell Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telehealth, Healthcare, Online Visits, Cash Pay, and US.


  Bidwell Health''s developer surface includes engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Bidwell Health Plans Pricing
  plan_count: 1
  slug: bidwellhealth-com-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 17.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.14
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bidwell Health Domain Security
  slug: bidwellhealth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bidwellhealth-com
tags:
- Telehealth
- Healthcare
- Online Visits
- Cash Pay
- US
website: https://bidwellhealth.com/
---
