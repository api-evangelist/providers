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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/formhealth/hosts/formhealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formhealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/formhealth/vendors/formhealth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formhealth-vendors.yml
- group: auth
  href: https://artifacts.apis.io/formhealth/security/formhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.formhealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.formhealth.com/about-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.formhealth.com/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.formhealth.com/cookie-policy/
- group: operate
  title: ''
  type: Contact
  url: https://www.formhealth.com/contact-us/
coverage:
  checked: '2026-12-02'
  detail: The provider's website is a JavaScript‑rendered site with no machine‑readable API specification discovered.
  evidence:
  - status: 200
    url: https://www.formhealth.com/about-us/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Form Health is an independent provider of functional capacity assessments and return‑to‑work support services for insurance, occupational health and employer markets across Europe. Established in 1999, they deliver work‑focused assessments using a biopsychosocial model, offering detailed reports and rehabilitation plans to help individuals return to work while reducing costs for insurers and employers.
image: https://formhealth.com/api/og/?title=Work-Focussed+Assessments+and+Vocational+Rehabilitation&subtitle=Helping+people+prepare+for%2C+return+to+and+thrive+at+work
layout: provider
modified: '2026-12-01'
name: Form Health
nav: Providers
network: true
overview: 'Form Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Rehabilitation, Assessment, and Europe.


  Form Health''s developer surface includes documentation and 7 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 8.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.42
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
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
  previous_composite: 7.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/formhealth/formhealth-2026-12-08T210501.png
security:
- kind: domain-security
  name: Form Health Domain Security
  slug: formhealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: formhealth
tags:
- Company
- Health
- Rehabilitation
- Assessment
- Europe
website: https://www.formhealth.com
---
