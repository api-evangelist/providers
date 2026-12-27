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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/apus/well-known/apus-clarity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apus-clarity-security.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://dev.apu.apus.edu/tuition-and-financing/tuition-and-fees/
- group: agent
  href: https://artifacts.apis.io/apus/well-known/apus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apus-well-known.yml
- group: operate
  title: ''
  type: Support
  url: https://www.amu.apus.edu/help/
- group: commercial
  href: https://artifacts.apis.io/apus/plans/apus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apus-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: design
  href: https://artifacts.apis.io/apus/conformance/apus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apus/llms/apus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apus-llms.txt
- group: other
  href: https://artifacts.apis.io/apus/hosts/apus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apus-hosts.yml
- group: other
  href: https://artifacts.apis.io/apus/vendors/apus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apus-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.apus.edu/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.apus.edu/about/leadership/board-of-trustees/ms-paula-singer/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.apus.edu/
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.apu.apus.edu/transfer-credit/getting-started/transfer-credit-evaluations/
- group: auth
  href: https://artifacts.apis.io/apus/security/apus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apus/security/apus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apusapps.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://www.apus.edu/aboutus/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apus.edu/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apus.edu/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.apus.edu/news-center/
- group: commercial
  href: https://artifacts.apis.io/apus/terms/apus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apus/privacy/apus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apus/eligibility/apus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apus/ai-preferences/apus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/apus/data-license/apus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apus-data-license.yml
coverage:
  checked: '2026-09-25'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://dev.apus.edu/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-25'
description: Apus, operating as the American Public University System, is a U.S.-based higher education institution offering online degree programs through its colleges including American Public University and American Military University. The system provides accredited undergraduate and graduate programs, serves military and civilian students, and is a subsidiary of American Public Education, Inc. It emphasizes flexible learning, veteran benefits, and a mission to deliver accessible education worldwide.
image: https://www.apus.edu/images/shared/og/system-default-og.png
layout: provider
modified: '2026-09-25'
name: Apus
nav: Providers
network: true
overview: 'Apus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, E-Learning, Higher ED, Veterans, and Accreditation.


  Apus'' developer surface includes pricing, support, getting-started guide, documentation, engineering blog, and 21 more developer resources.'
plans:
- name: Apus Plans Pricing
  plan_count: 7
  slug: apus-plans-pricing
random_paper: 1
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 18.4
      score: 25.4
      weight: 0.15
    base: 31.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.07
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 69.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 32.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apus/apus-2026-10-11T100054.png
security:
- kind: domain-security
  name: Apus Domain Security
  slug: apus-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Apus Vulnerability Disclosure
  slug: apus-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apus
tags:
- Education
- E-Learning
- Higher ED
- Veterans
- Accreditation
website: https://www.apusapps.com/en/
---
