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
  href: https://artifacts.apis.io/signix/plans/signix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signix-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/signix/hosts/signix-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/signix-hosts.yml
- group: other
  href: https://artifacts.apis.io/signix/vendors/signix-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/signix-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.signix.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.signix.com
- group: start
  title: ''
  type: SignUp
  url: https://www.signix.com/registering-with-signix-video
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.signix.com/privacy-policy-2023
- group: commercial
  title: ''
  type: Pricing
  url: https://www.signix.com/pricing-co-mock-up
- group: company
  title: ''
  type: Newsroom
  url: https://www.signix.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.signix.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.signix.com/blog
- group: auth
  href: https://artifacts.apis.io/signix/security/signix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.signix.com
coverage:
  checked: '2026-12-21'
  detail: No OpenAPI, AsyncAPI, GraphQL or other contract found on api.signix.com or related hosts.
  evidence:
  - status: timeout
    url: https://api.signix.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: SIGNiX is a digital and electronic signature provider offering a cloud‑based platform for true digital signatures, remote online notarization, and compliance‑focused solutions. Their services include MyDoX digital signatures, eNotary remote online notarization, PharmaDoX for life‑science compliance, and a flexible Digital Signature API. SIGNiX emphasizes bank‑grade security, cryptographic sealing, and tamper‑evident records, serving industries such as banking, legal, healthcare, real estate, and government. The company highlights billions of signatures processed, multiple patents, and over 20 years in business, positioning itself as a leading North American provider of secure e‑signature and notarization technology.
layout: provider
modified: '2026-12-21'
name: SIGNiX
nav: Providers
network: true
overview: 'SIGNiX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Signature, Remote Online Notarization, Real Estate, Healthcare, and Government.


  SIGNiX''s developer surface includes support, signup flow, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: SIGNiX Plans Pricing
  plan_count: 6
  slug: signix-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SIGNiX Domain Security
  slug: signix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: signix
tags:
- Digital Signature
- Remote Online Notarization
- Real Estate
- Healthcare
- Government
website: https://www.signix.com
---
