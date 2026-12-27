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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/vetster/plans/vetster-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vetster-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/vetster/llms/vetster-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vetster-llms.txt
- group: auth
  href: https://artifacts.apis.io/vetster/well-known/vetster-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vetster-help-security.txt
- group: agent
  href: https://artifacts.apis.io/vetster/well-known/vetster-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vetster-well-known.yml
- group: other
  href: https://artifacts.apis.io/vetster/hosts/vetster-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vetster-hosts.yml
- group: other
  href: https://artifacts.apis.io/vetster/vendors/vetster-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vetster-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.vetster.com/auth/log-in
- group: docs
  title: ''
  type: Documentation
  url: https://help.vetster.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vetster
- group: auth
  href: https://artifacts.apis.io/vetster/security/vetster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vetster-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vetster.com/
- group: operate
  title: ''
  type: Support
  url: https://vetster.com/en-us/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.vetster.com/en
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vetster.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://vetster.com/en-us/plus
- group: company
  title: ''
  type: Blog
  url: https://vetster.com/en/press-and-media
- group: company
  title: ''
  type: About
  url: https://vetster.com/en-us/about
- group: company
  title: ''
  type: Careers
  url: https://vetster.com/en-us/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vetster.com/en-us/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vetster.com/en-us/legal/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vetster/
created: '2026-12-24'
description: Vetster (Vetster, Inc.) is a digital-first veterinary care platform that connects pet owners with licensed veterinarians across North America for online video consultations, 24/7. It treats dogs, cats and many other species, including horses, reptiles, birds and small pets. It also runs VetsterRx, an online pet pharmacy, and Vetster Plus, a pet health subscription, and offers programs for veterinarians who want to grow a virtual practice and for employers. No public developer API or API documentation is published on its site.
image: https://vetster-public.s3.amazonaws.com/seo/vetster-thumbnail-1200x630@2x.jpg
layout: provider
modified: '2026-12-24'
name: Vetster
nav: Providers
network: true
overview: 'Vetster is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Veterinary, Pet Care, Telehealth, and Online Pharmacy.


  Vetster''s developer surface includes documentation, support, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Vetster Plans Pricing
  plan_count: 2
  slug: vetster-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Vetster Rate Limits
  slug: vetster-rate-limits
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 12.1
      score: 14.9
      weight: 0.15
    base: 24.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.65
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vetster Domain Security
  slug: vetster-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vetster
tags:
- Company
- Veterinary
- Pet Care
- Telehealth
- Online Pharmacy
- Healthcare
website: https://vetster.com/
---
