---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/orbitel/plans/orbitel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orbitel-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/orbitel/hosts/orbitel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbitel-hosts.yml
- group: auth
  href: https://artifacts.apis.io/orbitel/security/orbitel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbitel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orbitel.in/
- group: commercial
  title: ''
  type: Pricing
  url: https://orbitel.in/pricing.html
- group: company
  title: ''
  type: Blog
  url: https://orbitel.in/blogs.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orbitel.in/terms&condition.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orbitel.in/privacypolicy.html
- group: company
  title: ''
  type: AboutUs
  url: https://orbitel.in/aboutus.html
- group: operate
  title: ''
  type: Contact
  url: https://orbitel.in/contactus.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://orbitel.in/cpaaspanel.html
- group: operate
  title: ''
  type: Support
  url: https://orbitel.in/contactus.html
- group: commercial
  href: https://artifacts.apis.io/orbitel/terms/orbitel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orbitel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orbitel/privacy/orbitel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orbitel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/orbitel/eligibility/orbitel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/orbitel-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/orbitel/data-license/orbitel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/orbitel-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: Orbitel publishes no public API documentation. Its panel page (cpaaspanel.html) is a services dashboard that links to login-walled customer apps (bulksms.orbitel.in is an Angular app behind a login); common docs paths on orbitel.in and bulksms.orbitel.in answer 404, and rcs.orbitel.in did not answer. The Documentation and APIReference pointers that named the panel page were removed on 2026-11-25 (roadmap#1159), since it holds no reference.
  evidence:
  - status: 200
    url: https://orbitel.in/cpaaspanel.html
  - status: 200
    url: https://bulksms.orbitel.in/
  - status: 404
    url: https://orbitel.in/api
  - status: 404
    url: https://orbitel.in/docs
  - status: 404
    url: https://bulksms.orbitel.in/api
  reason: login-required
  state: gated
created: '2026-10-15'
description: Orbitel is an Indian Communications Platform as a Service (CPaaS) provider offering SMS, WhatsApp, Voice, Email, and RCS solutions. The company markets enterprise‑grade messaging infrastructure with regulatory compliance, high delivery uptime, and multi‑channel support. While Orbitel promotes its services on its website, it does not publicly expose API documentation or specifications, focusing instead on reseller and enterprise sales channels.
layout: provider
modified: '2026-10-15'
name: Orbitel
nav: Providers
network: true
overview: 'Orbitel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CPaaS, Messaging, SMS, and WhatsApp.


  Orbitel''s developer surface includes pricing, engineering blog, support, and 13 more developer resources.'
plans:
- name: Orbitel Plans Pricing
  plan_count: 16
  slug: orbitel-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 20.4
      score: 6.7
      weight: 0.15
    base: 20.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.51
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.1
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.7
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 19.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/orbitel/orbitel-2026-11-03T140723.png
security:
- kind: domain-security
  name: Orbitel Domain Security
  slug: orbitel-domain-security
  summary_line: TLSv1.2 · DMARC
slug: orbitel
tags:
- Company
- CPaaS
- Messaging
- SMS
- WhatsApp
- Voice
- Email
- RCS
website: https://orbitel.in/
---
