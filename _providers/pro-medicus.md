---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: design
  href: https://artifacts.apis.io/pro-medicus/conformance/pro-medicus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pro-medicus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pro-medicus/well-known/pro-medicus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pro-medicus-well-known.yml
- group: other
  href: https://artifacts.apis.io/pro-medicus/hosts/pro-medicus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pro-medicus-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pro-medicus/security/pro-medicus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pro-medicus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.promed.com.au/
- group: company
  title: ''
  type: About
  url: https://www.promed.com.au/about/
- group: operate
  title: ''
  type: Support
  url: https://www.promed.com.au/support/
- group: operate
  title: ''
  type: Contact
  url: https://www.promed.com.au/contact/
- group: company
  title: ''
  type: Newsroom
  url: https://www.promed.com.au/news/
- group: other
  title: ''
  type: Events
  url: https://www.promed.com.au/events/
- group: other
  title: ''
  type: Leadership
  url: https://www.promed.com.au/about/management/
- group: auth
  title: ''
  type: Compliance
  url: https://www.promed.com.au/about/compliance/
- group: company
  title: ''
  type: Investors
  url: https://www.promed.com.au/investors/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.promed.com.au/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.promed.com.au/privacy-statement/
- group: commercial
  href: https://artifacts.apis.io/pro-medicus/terms/pro-medicus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pro-medicus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pro-medicus/privacy/pro-medicus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pro-medicus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pro-medicus/compliance/pro-medicus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pro-medicus-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/pro-medicus/data-license/pro-medicus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pro-medicus-data-license.yml
created: '2026-10-22'
description: 'Pro Medicus Limited (promed.com.au) is an Australian imaging IT provider delivering services and solutions to hospitals, imaging centres and healthcare groups worldwide. It builds radiology information systems (RIS), picture archiving and communication systems (PACS) and advanced visualization software under the Visage brand: Visage RIS, Visage RIS/PACS, Visage 7, Visage Ease Pro and Visage Ease. No public developer API, API documentation or developer portal was found on its website. Originally surfaced via the API Evangelist harvest backlog (australia-apidays-2026).'
image: https://www.promed.com.au/wp-content/uploads/2015/02/Retina.png
layout: provider
modified: '2026-10-22'
name: Pro Medicus
nav: Providers
network: true
overview: 'Pro Medicus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Imaging, Radiology, and PACS.


  Pro Medicus'' developer surface includes support and 18 more developer resources.'
plans:
- name: Pro Medicus Plans Pricing
  plan_count: 0
  slug: pro-medicus-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Pro Medicus Rate Limits
  slug: pro-medicus-rate-limits
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 13.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.25
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pro-medicus/pro-medicus-2026-11-03T141509.png
security:
- kind: domain-security
  name: Pro Medicus Domain Security
  slug: pro-medicus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pro-medicus
tags:
- Company
- Healthcare
- Medical Imaging
- Radiology
- PACS
- RIS
- Health IT
- Australia
website: https://www.promed.com.au/
---
