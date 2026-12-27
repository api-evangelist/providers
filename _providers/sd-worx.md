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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.sdworx.com/en-en/about-sd-worx/trust-centre
- group: agent
  href: https://artifacts.apis.io/sd-worx/llms/sd-worx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sd-worx-llms.txt
- group: auth
  href: https://artifacts.apis.io/sd-worx/well-known/sd-worx-read-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sd-worx-read-security.txt
- group: agent
  href: https://artifacts.apis.io/sd-worx/well-known/sd-worx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sd-worx-well-known.yml
- group: other
  href: https://artifacts.apis.io/sd-worx/hosts/sd-worx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sd-worx-hosts.yml
- group: other
  href: https://artifacts.apis.io/sd-worx/vendors/sd-worx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sd-worx-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.sdworx.com/en-en/about-sd-worx/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sdworx.com/en-en/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.sdworx.com/en-en/about-sd-worx/press
- group: start
  title: ''
  type: Login
  url: https://www.sdworx.com/en-en/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SDWorx
- group: auth
  href: https://artifacts.apis.io/sd-worx/security/sd-worx-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sd-worx-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sd-worx/security/sd-worx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sd-worx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sdworx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sdworx.com/en-en/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.sdworx.com/en-en/contact-us
- group: other
  href: https://artifacts.apis.io/sd-worx/privacy/sd-worx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sd-worx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sd-worx/compliance/sd-worx-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sd-worx-compliance.yml
coverage:
  checked: '2026-10-27'
  detail: The developer documentation is a JavaScript‑rendered site with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.sdworx.com/en-en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: SD Worx is a leading European provider of HR, payroll and workforce management solutions. They help organisations across Europe streamline HR processes, payroll, time‑and‑attendance, and employee engagement, enabling businesses to focus on growth. Their cloud‑based platform combines compliance expertise with modern technology to support companies of all sizes.
layout: provider
modified: '2026-10-27'
name: SD Worx
nav: Providers
network: true
overview: 'SD Worx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Human Resources, Payroll, Workforce Management, Europe, and Cloud.


  SD Worx''s developer surface includes documentation and 17 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 18.8
      score: 18.3
      weight: 0.15
    base: 18.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.15
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sd-worx/sd-worx-2026-11-03T142917.png
security:
- kind: domain-security
  name: SD Worx Domain Security
  slug: sd-worx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: SD Worx Trust Center
  slug: sd-worx-trust-center
  summary_line: ISO 27001, GDPR
slug: sd-worx
tags:
- Human Resources
- Payroll
- Workforce Management
- Europe
- Cloud
website: https://www.sdworx.com/
---
