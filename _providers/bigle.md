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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bigle/hosts/bigle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bigle-hosts.yml
- group: other
  href: https://artifacts.apis.io/bigle/vendors/bigle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bigle-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.biglelegal.com/en/policies/legal-notice
- group: operate
  title: ''
  type: Support
  url: https://support.biglelegal.com/en/knowledge-base/bigle-legal-api
- group: start
  title: ''
  type: SignUp
  url: https://www.biglelegal.com/en/sign-up
- group: auth
  title: ''
  type: Security
  url: https://www.biglelegal.com/en/policies/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.biglelegal.com/en/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.biglelegal.com/en/company/press
- group: start
  title: ''
  type: GettingStarted
  url: https://www.biglelegal.com/en/get-started
- group: company
  title: ''
  type: Blog
  url: https://blog.biglelegal.com/en
- group: auth
  href: https://artifacts.apis.io/bigle/security/bigle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bigle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.biglelegal.com
- group: commercial
  href: https://artifacts.apis.io/bigle/terms/bigle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bigle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bigle/privacy/bigle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bigle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bigle/eligibility/bigle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bigle-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bigle/data-license/bigle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bigle-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://blog.biglelegal.com/mcp
  - status: 403
    url: https://support.biglelegal.com/mcp
  - status: 200
    url: https://www.biglelegal.com
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: Bigle provides an all‑in‑one cloud‑based Contract Lifecycle Management (CLM) software platform that automates legal operations for companies. The suite includes document automation, contract management, electronic signature, intelligent workflows and a generative AI assistant called Libra. It serves legal departments across sectors such as real estate, corporations, law firms and notaries, offering integrations with other business software and a focus on security and compliance.
image: https://cdn.prod.website-files.com/5dc1853887ad3ecba18bb835/5de52ec15f17623aec4528d8_Logo%20Bigle%20Legal%202019%20cut-p-500.png
layout: provider
modified: '2026-10-25'
name: Bigle
nav: Providers
network: true
overview: 'Bigle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Contract Lifecycle Management, Legal Tech, E-Signature, Generative AI, and Real Estate.


  Bigle''s developer surface includes support, signup flow, getting-started guide, engineering blog, and 12 more developer resources.'
plans:
- name: Bigle Plans Pricing
  plan_count: 0
  slug: bigle-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 18.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.63
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bigle/bigle-2026-11-03T121716.png
security:
- kind: domain-security
  name: Bigle Domain Security
  slug: bigle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bigle
tags:
- Contract Lifecycle Management
- Legal Tech
- E-Signature
- Generative AI
- Real Estate
- Corporations
- Law Firms
- Notaries
website: https://www.biglelegal.com
---
