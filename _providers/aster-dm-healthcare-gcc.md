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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 13.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  title: ''
  type: Leadership
  url: https://www.asterdmhealthcare.com/about-us/leadership
- group: agent
  href: https://artifacts.apis.io/aster-dm-healthcare-gcc/llms/aster-dm-healthcare-gcc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aster-dm-healthcare-gcc-llms.txt
- group: agent
  href: https://artifacts.apis.io/aster-dm-healthcare-gcc/well-known/aster-dm-healthcare-gcc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aster-dm-healthcare-gcc-well-known.yml
- group: other
  href: https://artifacts.apis.io/aster-dm-healthcare-gcc/hosts/aster-dm-healthcare-gcc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aster-dm-healthcare-gcc-hosts.yml
- group: other
  href: https://artifacts.apis.io/aster-dm-healthcare-gcc/vendors/aster-dm-healthcare-gcc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aster-dm-healthcare-gcc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aster-dm-healthcare-gcc/security/aster-dm-healthcare-gcc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aster-dm-healthcare-gcc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.asterdmhealthcare.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asterdmhealthcare.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.asterdmhealthcare.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.asterdmhealthcare.com/about-us/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.asterdmhealthcare.com/contactus
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/asterdmhealthcare/
- group: other
  title: ''
  type: X
  url: https://x.com/ASTERHealthcare
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCstvt14czVBR1MVUQtnzEKA
coverage:
  checked: '2026-12-09'
  detail: Aster DM Healthcare's GCC group site (TYPO3) links only hospital, clinic, pharmacy and myAster consumer brands; its llms.txt names no developer docs, no OpenAPI/agent-card exists on www.asterdmhealthcare.com or www.myaster.com, and partners.asterdmhealthcare.com is an Akamai EAA staff/partner login gateway, not an API.
  evidence:
  - status: 200
    url: https://www.asterdmhealthcare.com/llms.txt
  - status: 404
    url: https://www.myaster.com/openapi.json
  - status: 404
    url: https://www.myaster.com/.well-known/agent-card.json
  - status: 200
    url: https://partners.asterdmhealthcare.com/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Aster DM Healthcare is the Dubai-headquartered integrated healthcare group operating hospitals, clinics, pharmacies, diagnostics and digital health services across the GCC (UAE, Oman, Saudi Arabia, Qatar and Bahrain) under brands including Aster, Medcare and Access. This record covers the GCC business that was separated from the India-listed Aster DM Healthcare Limited (asterdmhealthcare.in). It runs the myAster consumer app for pharmacy orders and doctor consultations but publishes no public developer program or API.
image: https://www.asterdmhealthcare.com/fileadmin/user_upload/2024-04-02-min.png
layout: provider
modified: '2026-12-09'
name: Aster DM Healthcare
nav: Providers
network: true
overview: 'Aster DM Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Hospitals, Pharmacy, and Digital Health.


  Aster DM Healthcare''s developer surface includes YouTube channel and 13 more developer resources.'
plans:
- name: Aster DM Healthcare Plans Pricing
  plan_count: 0
  slug: aster-dm-healthcare-gcc-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Aster DM Healthcare Rate Limits
  slug: aster-dm-healthcare-gcc-rate-limits
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 12.1
      score: 10.1
      weight: 0.15
    base: 7.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.29
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Aster DM Healthcare Domain Security
  slug: aster-dm-healthcare-gcc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aster-dm-healthcare-gcc
tags:
- Company
- Healthcare
- Hospitals
- Pharmacy
- Digital Health
- United Arab Emirates
- GCC
website: https://www.asterdmhealthcare.com/
---
