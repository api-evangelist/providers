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
api_count: 1
apis:
- description: API for accessing Forage's virtual job simulations and career resources.
  name: Forage API
  slug: forage-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/theforage-com/hosts/theforage-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theforage-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theforage-com/vendors/theforage-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theforage-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theforage.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.theforage.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theforage.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/theforage
- group: auth
  href: https://artifacts.apis.io/theforage-com/security/theforage-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/theforage-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/theforage-com/security/theforage-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theforage-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theforage.com/
- group: company
  title: ''
  type: Blog
  url: https://www.theforage.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://enterprise.theforage.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.theforage.com/student-signup
- group: start
  title: ''
  type: SignUp
  url: https://www.theforage.com/student-signup
coverage:
  checked: '2026-10-29'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.theforage.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Forage provides free virtual job simulations and career preparation resources, partnering with top employers to offer hands‑on experience across industries such as finance, engineering, consulting, and cybersecurity. Users can explore simulations, build skills, and showcase their work to potential employers, while enterprises and educators access tailored programs for talent development and recruitment.
image: https://cdn-assets.theforage.com/images/meta-image-homepage.png
layout: provider
modified: '2026-10-29'
name: Forage
nav: Providers
network: true
overview: 'Forage is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Careers, Simulation, and Talent.


  Forage''s developer surface includes engineering blog, getting-started guide, signup flow, and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 18.4
      score: 20.7
      weight: 0.15
    base: 17.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/theforage-com/theforage-com-2026-11-03T144618.png
security:
- kind: domain-security
  name: Forage Domain Security
  slug: theforage-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Forage Vulnerability Disclosure
  slug: theforage-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: theforage-com
tags:
- Company
- Education
- Careers
- Simulation
- Talent
website: https://theforage.com/
---
