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
- group: agent
  href: https://artifacts.apis.io/scouthealth-com/llms/scouthealth-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scouthealth-com-llms.txt
- group: other
  href: https://artifacts.apis.io/scouthealth-com/hosts/scouthealth-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scouthealth-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scouthealth-com/vendors/scouthealth-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scouthealth-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scouthealth-com/security/scouthealth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scouthealth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scouthealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scouthealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scouthealth.com/terms-of-service
- group: operate
  title: ''
  type: Contact
  url: https://www.scouthealth.com/contact
- group: company
  title: ''
  type: Newsroom
  url: https://www.scouthealth.com/press/carb-x-funding
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tryoutscout/
- group: start
  title: ''
  type: SignUp
  url: https://form.typeform.com/to/QKRvaDFs
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.scouthealth.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Scout is a pre-clearance molecular diagnostics device maker whose site (www.scouthealth.com, its llms.txt and sitemap) lists only product, team, press and legal pages, with no docs or API reference, and api.scouthealth.com does not resolve in DNS.
  evidence:
  - status: 200
    url: https://www.scouthealth.com/
  - status: 200
    url: https://www.scouthealth.com/llms.txt
  - status: 200
    url: https://www.scouthealth.com/sitemap.xml
  - status: 404
    url: https://www.scouthealth.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Scout (Scout Health Inc., Santa Clara, California; Y Combinator-backed) builds a portable molecular diagnostics platform: a small reusable Scout Hub instrument, shelf-stable single-use tests built on its patented isothermal Loop-de-Loop chemistry, and the Scout Connect app that runs the test, shows the result and connects the patient to care, aiming for lab-grade results in under 30 minutes in clinics, pharmacies or at home. Its first test, STI Scout, is in clinical evaluation; the device is investigational and not FDA cleared. Scout publishes no public API or developer program.'
image: https://www.scouthealth.com/images/scout-og-image.png
layout: provider
modified: '2026-12-23'
name: Scout
nav: Providers
network: true
overview: 'Scout is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Diagnostics, Molecular Testing, and Point of Care.


  Scout''s developer surface includes signup flow and 11 more developer resources.'
plans:
- name: Scout Plans Pricing
  plan_count: 0
  slug: scouthealth-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Scout Rate Limits
  slug: scouthealth-com-rate-limits
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 12.1
      score: 11.6
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scout Domain Security
  slug: scouthealth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: scouthealth-com
tags:
- Company
- Healthcare
- Diagnostics
- Molecular Testing
- Point of Care
- Medical Devices
website: https://www.scouthealth.com/
---
