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
- group: agent
  href: https://artifacts.apis.io/docvita/llms/docvita-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docvita-llms.txt
- group: other
  href: https://artifacts.apis.io/docvita/hosts/docvita-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docvita-hosts.yml
- group: other
  href: https://artifacts.apis.io/docvita/vendors/docvita-vendors.yml
  title: ''
  type: Vendors
  url: vendors/docvita-vendors.yml
- group: auth
  href: https://artifacts.apis.io/docvita/security/docvita-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docvita-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docvita.com
- group: company
  title: ''
  type: Blog
  url: https://docvita.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://docvita.com/contact-us/
- group: start
  title: ''
  type: GettingStarted
  url: https://docvita.com/get-started-with-therapy
- group: start
  title: ''
  type: Login
  url: https://docvita.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docvita.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docvita.com/privacy-policy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/docvita
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/docvita
created: '2026-12-15'
description: DocVita (DocVita, Inc., Y Combinator-backed) is an online mental-health care platform in India that matches people with verified, experienced therapists and psychiatrists. Users can browse a directory of experts by city, condition and therapy type (CBT, DBT, EMDR, REBT, art therapy), view session costs, and book appointments held online via Google Meet or in person. DocVita does not publish a public developer API or developer documentation on its website.
image: https://resized-docvita-assets.s3.amazonaws.com/-NcwHLKeClFbIzMKvOna.webp
layout: provider
modified: '2026-12-15'
name: DocVita
nav: Providers
network: true
overview: 'DocVita is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Mental Health, Therapy, and Telehealth.


  DocVita''s developer surface includes engineering blog, support, getting-started guide, and 10 more developer resources.'
plans:
- name: DocVita Plans Pricing
  plan_count: 0
  slug: docvita-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: DocVita Rate Limits
  slug: docvita-rate-limits
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 12.1
      score: 6.0
      weight: 0.15
    base: 14.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.89
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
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
  previous_composite: 13.2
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
security:
- kind: domain-security
  name: DocVita Domain Security
  slug: docvita-domain-security
  summary_line: TLSv1.3
slug: docvita
tags:
- Company
- Healthcare
- Mental Health
- Therapy
- Telehealth
- Psychiatry
- India
website: https://docvita.com
---
