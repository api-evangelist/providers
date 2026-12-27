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
- group: commercial
  href: https://artifacts.apis.io/joon-health/plans/joon-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/joon-health-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/joon-health/conformance/joon-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/joon-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/joon-health/hosts/joon-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joon-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/joon-health/vendors/joon-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joon-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/joon-health/security/joon-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joon-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joonhealth.co
- group: start
  title: ''
  type: GettingStarted
  url: https://joonhealth.co/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://joonhealth.co/pricing
- group: auth
  title: ''
  type: Compliance
  url: https://joonhealth.co/hipaa-compliance
- group: company
  title: ''
  type: Blog
  url: https://www.joonapp.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.joonapp.io/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joonapp.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joonapp.io/privacy-policy
created: '2026-12-17'
description: Joon Health (Joon App, Inc.) is a pediatric behavioral health platform. It supports families at home with routines, self-care, coaching and therapy, and gives ABA clinics and BCBAs a HIPAA-compliant parent training platform. Clinicians use it to assign learning modules, have caregivers collect behavior data in a mobile app, track parent goals, run token economy reward systems and automate session notes with AI. It is a sibling of the Joon behavior app for kids (joonapp.io) and is backed by Y Combinator. No public API documentation was found on its site.
image: https://cdn.prod.website-files.com/64432c80733e8376217b48b9/6445c2705abaf55468d6387c_image%2018%20(1).png
layout: provider
modified: '2026-12-17'
name: Joon Health
nav: Providers
network: true
overview: 'Joon Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Behavioral Health, Pediatrics, and ABA Therapy.


  Joon Health''s developer surface includes getting-started guide, pricing, engineering blog, support, and 9 more developer resources.'
plans:
- name: Joon Health Plans Pricing
  plan_count: 4
  slug: joon-health-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Joon Health Rate Limits
  slug: joon-health-rate-limits
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 12.1
      score: 16.8
      weight: 0.15
    base: 20.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.73
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Joon Health Domain Security
  slug: joon-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: joon-health
tags:
- Company
- Healthcare
- Behavioral Health
- Pediatrics
- ABA Therapy
- Parent Training
- HIPAA
website: https://joonhealth.co
---
