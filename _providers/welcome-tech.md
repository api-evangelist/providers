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
  href: https://artifacts.apis.io/welcome-tech/plans/welcome-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/welcome-tech-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/welcome-tech/hosts/welcome-tech-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/welcome-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/welcome-tech/vendors/welcome-tech-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/welcome-tech-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://welcome.tech/about/team
- group: auth
  href: https://artifacts.apis.io/welcome-tech/security/welcome-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/welcome-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://welcome.tech/
- group: company
  title: ''
  type: About
  url: https://welcome.tech/about
- group: operate
  title: ''
  type: Support
  url: https://welcome.tech/about/contact
- group: other
  title: ''
  type: EmployerSolutions
  url: https://welcome.tech/enterprise
- group: commercial
  title: ''
  type: TermsOfService
  url: https://welcome.tech/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://welcome.tech/legal/terms-and-conditions
- group: operate
  title: ''
  type: CommunityPlatform
  url: https://saberespoder.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/welcome-technologies-us
- group: other
  title: ''
  type: VenueListing
  url: https://www.nasdaqprivatemarket.com/company/welcome-tech/
created: '2026-12-25'
description: Welcome Tech (Welcome Technologies, styled WelcomeTech) is a Los Angeles-based technology and services company building a platform for immigrant households in the United States. Its community brand SABEResPODER provides in-language guidance on healthcare, education and financial decisions, and it offers financial tools, health services, jobs and income resources, discounts and rewards, the Welcome+ membership, and employer solutions for enterprises. It is privately held and its shares are listed on Nasdaq Private Market. No public developer API or documentation has been found on its site.
image: https://welcome.tech/_next/static/media/logo-white.a279e709.png
layout: provider
modified: '2026-12-25'
name: Welcome Tech
nav: Providers
network: true
overview: 'Welcome Tech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Immigrants, Financial Inclusion, and Health Services.


  Welcome Tech''s developer surface includes support and 13 more developer resources.'
plans:
- name: Welcome Tech Plans Pricing
  plan_count: 1
  slug: welcome-tech-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Welcome Tech Rate Limits
  slug: welcome-tech-rate-limits
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 12.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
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
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Welcome Tech Domain Security
  slug: welcome-tech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: welcome-tech
tags:
- Company
- Fintech
- Immigrants
- Financial Inclusion
- Health Services
- Hispanic Community
- Membership
website: https://welcome.tech/
---
