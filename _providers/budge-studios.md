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
- description: Budge Studios provides mobile app services but does not expose a public API.
  name: Budge Studios API
  slug: budge-studios-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/budge-studios/conformance/budge-studios-conformance.yml
  title: ''
  type: Conformance
  url: conformance/budge-studios-conformance.yml
- group: other
  href: https://artifacts.apis.io/budge-studios/hosts/budge-studios-hosts.yml
  title: ''
  type: Hosts
  url: hosts/budge-studios-hosts.yml
- group: other
  href: https://artifacts.apis.io/budge-studios/vendors/budge-studios-vendors.yml
  title: ''
  type: Vendors
  url: vendors/budge-studios-vendors.yml
- group: auth
  href: https://artifacts.apis.io/budge-studios/security/budge-studios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/budge-studios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://budgestudios.com
- group: docs
  title: ''
  type: Documentation
  url: https://budgestudios.com/en/
- group: operate
  title: ''
  type: Support
  url: https://budgestudios.com/en/support/
- group: company
  title: ''
  type: Careers
  url: https://budgestudios.com/en/careers/
- group: company
  title: ''
  type: AboutUs
  url: https://budgestudios.com/en/about-us/
- group: operate
  title: ''
  type: Contact
  url: https://budgestudios.com/en/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://budgestudios.com/en/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://budgestudios.com/en/legal/terms-of-use/
- group: commercial
  title: ''
  type: LegalNotices
  url: https://budgestudios.com/en/legal/legal-notices/
- group: other
  title: ''
  type: EULA
  url: https://budgestudios.com/en/legal/eula/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://budgestudios.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Budge Studios creates mobile apps for children, offering a portfolio of popular branded experiences such as Dora, Paw Patrol, Barbie, and Frozen. Their mission is to thrill, educate, and entertain kids worldwide through creative, family‑friendly apps that comply with strict privacy laws like COPPA. With over 2 billion downloads, Budge Studios focuses on safe, universally playable experiences across multiple languages and platforms.
image: https://budgestudios.com/workspace/uploads/config/budge-partage_site-1477344107.png
layout: provider
modified: '2026-12-13'
name: Budge Studios
nav: Providers
network: true
overview: 'Budge Studios is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile App, Kids, Education, and Entertainment.


  Budge Studios'' developer surface includes documentation, support, and 12 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 18.4
      score: 14.8
      weight: 0.15
    base: 11.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Budge Studios Domain Security
  slug: budge-studios-domain-security
  summary_line: TLSv1.3 · DMARC
slug: budge-studios
tags:
- Company
- Mobile App
- Kids
- Education
- Entertainment
website: https://budgestudios.com
---
