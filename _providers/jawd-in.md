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
- group: agent
  href: https://artifacts.apis.io/jawd-in/llms/jawd-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jawd-in-llms.txt
- group: other
  href: https://artifacts.apis.io/jawd-in/hosts/jawd-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jawd-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/jawd-in/vendors/jawd-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jawd-in-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jawd-in/security/jawd-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jawd-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jawd.in/
- group: docs
  title: ''
  type: Documentation
  url: https://jawd.in/#mechanics
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jawd.in/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jawd.in/terms.html
- group: company
  title: ''
  type: About
  url: https://jawd.in/about
- group: operate
  title: ''
  type: Contact
  url: https://jawd.in/contact
coverage:
  checked: '2026-11-12'
  detail: JAWD is a physical silicone jaw trainer product with no software API.
  evidence:
  - status: 200
    url: https://jawd.in/
  reason: not-a-software-company
  state: none
created: '2026-11-12'
description: JAWD is a progressive silicone jaw trainer sold in India. It offers three resistance levels—Cobalt 30 lb, Ember 50 lb, and Onyx 60 lb—for short daily bite‑training routines. The product is marketed as a fitness accessory, not a medical device, and includes free shipping across India with online payment options.
layout: provider
modified: '2026-11-12'
name: JAWD
nav: Providers
network: true
overview: 'JAWD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Health, Silicone, India, and Jaw Trainer.


  JAWD''s developer surface includes documentation and 9 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 12.1
      score: 6.0
      weight: 0.15
    base: 9.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jawd-in/jawd-in-2026-12-08T221632.png
security:
- kind: domain-security
  name: JAWD Domain Security
  slug: jawd-in-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jawd-in
tags:
- Fitness
- Health
- Silicone
- India
- Jaw Trainer
website: https://jawd.in/
---
