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
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/satchel/llms/satchel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/satchel-llms.txt
- group: auth
  href: https://artifacts.apis.io/satchel/well-known/satchel-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/satchel-help-security.txt
- group: agent
  href: https://artifacts.apis.io/satchel/well-known/satchel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/satchel-well-known.yml
- group: other
  href: https://artifacts.apis.io/satchel/hosts/satchel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/satchel-hosts.yml
- group: other
  href: https://artifacts.apis.io/satchel/vendors/satchel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/satchel-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.teamsatchel.com/legals/terms.html
- group: operate
  title: ''
  type: Support
  url: https://help.teamsatchel.com/en/articles/2904595-satchel-and-gdpr-compliance
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teamsatchel.com/legals/privacy_notice.html
- group: company
  title: ''
  type: Blog
  url: https://blog.teamsatchel.com
- group: start
  title: ''
  type: GettingStarted
  url: https://help.satchelone.com/en/articles/11065949-assessment-setup
- group: docs
  title: ''
  type: Documentation
  url: https://help.teamsatchel.com/
- group: auth
  href: https://artifacts.apis.io/satchel/security/satchel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/satchel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.teamsatchel.com/
- group: commercial
  href: https://artifacts.apis.io/satchel/terms/satchel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/satchel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/satchel/privacy/satchel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/satchel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/satchel/eligibility/satchel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/satchel-eligibility.yml
coverage:
  checked: '2026-10-29'
  detail: No public developer program or API documentation was found on Satchel's website or API subdomains.
  evidence:
  - status: 200
    url: https://www.teamsatchel.com/
  - status: null
    url: https://api.teamsatchel.com/
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: Satchel provides the award‑winning Show My Homework platform and the Satchel One learning suite, helping schools and teachers streamline homework tracking, attendance, timetables and classroom management. Based in London, the company focuses on reducing teacher workload through a SaaS solution that integrates behavior monitoring, content delivery and wellbeing tools for educators.
image: https://www.teamsatchel.com/assets/images/sticky-logo.png
layout: provider
modified: '2026-10-29'
name: Satchel
nav: Providers
network: true
overview: 'Satchel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Software-as-a-Service, and Learning Platform.


  Satchel''s developer surface includes support, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 20
rate_limits:
- limit_count: 0
  name: Satchel Rate Limits
  slug: satchel-rate-limits
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 18.4
      score: 17.4
      weight: 0.15
    base: 18.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.82
  coverage:
    artifact_dirs: 27
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/satchel/satchel-2026-11-03T142730.png
security:
- kind: authentication
  name: Satchel Authentication
  slug: satchel-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Satchel Domain Security
  slug: satchel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: satchel
tags:
- Company
- Education
- EdTech
- Software-as-a-Service
- Learning Platform
- Homework Management
- United Kingdom
website: https://www.teamsatchel.com/
---
