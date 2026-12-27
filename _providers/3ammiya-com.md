---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
  score: 2.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/3ammiya-com/hosts/3ammiya-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/3ammiya-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/3ammiya-com/vendors/3ammiya-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/3ammiya-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://3ammiya.com/register?next=%2Fsubmit
- group: auth
  href: https://artifacts.apis.io/3ammiya-com/security/3ammiya-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3ammiya-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://3ammiya.com/
- group: docs
  title: ''
  type: Documentation
  url: https://3ammiya.com/en/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://3ammiya.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://3ammiya.com/en/privacy
- group: operate
  title: ''
  type: Support
  url: https://3ammiya.com/en/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://3ammiya.com/en/learn
- group: commercial
  href: https://artifacts.apis.io/3ammiya-com/terms/3ammiya-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/3ammiya-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/3ammiya-com/privacy/3ammiya-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/3ammiya-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/3ammiya-com/eligibility/3ammiya-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/3ammiya-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/3ammiya-com/data-license/3ammiya-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/3ammiya-com-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract found at standard endpoints on api.3ammiya.com or 3ammiya.com.
  evidence:
  - status: 404
    url: https://api.3ammiya.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: 3ammiya is an online Egyptian Arabic dictionary and slang platform that crowdsources word meanings, expressions, and colloquial phrases. Users can submit new words, browse trending and latest entries, and explore definitions in both Arabic and English. The site offers social media integration, community contributions, and a searchable database of everyday language used across Egypt.
image: https://3ammiya.com/logo.svg
layout: provider
modified: '2026-10-31'
name: 3ammiya
nav: Providers
network: true
overview: '3ammiya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Dictionaries, Language, Arabic, Slang, and Community.


  3ammiya''s developer surface includes signup flow, documentation, support, getting-started guide, and 10 more developer resources.'
plans:
- name: 3ammiya Plans Pricing
  plan_count: 0
  slug: 3ammiya-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: 3ammiya Rate Limits
  slug: 3ammiya-com-rate-limits
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 12.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.83
  coverage:
    artifact_dirs: 24
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 26.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 12.8
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: 3ammiya Authentication
  slug: 3ammiya-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: 3ammiya Domain Security
  slug: 3ammiya-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: 3ammiya-com
tags:
- Dictionaries
- Language
- Arabic
- Slang
- Community
- Education
website: https://3ammiya.com/
---
