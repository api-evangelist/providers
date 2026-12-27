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
- group: agent
  href: https://artifacts.apis.io/otonexus/llms/otonexus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/otonexus-llms.txt
- group: other
  href: https://artifacts.apis.io/otonexus/hosts/otonexus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/otonexus-hosts.yml
- group: other
  href: https://artifacts.apis.io/otonexus/vendors/otonexus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/otonexus-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://otonexus.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://otonexus.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://otonexus.com/news
- group: auth
  href: https://artifacts.apis.io/otonexus/security/otonexus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/otonexus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://otonexus.com
coverage:
  checked: '2026-12-18'
  detail: OtoNexus Medical Technologies provides medical devices and does not expose a public API.
  evidence:
  - status: 200
    url: https://otonexus.com
  reason: not-a-software-company
  state: none
created: '2026-12-18'
description: OtoNexus Medical Technologies develops an ultrasound otoscope to provide objective information during ear examinations, aiming to improve clinical outcomes, reduce unnecessary antibiotic use, and lower healthcare costs. The mission is to create a simple, affordable, portable, non‑invasive diagnostic tool that delivers objective data in seconds, helping healthcare providers assess middle‑ear conditions with confidence. The technology is not FDA‑cleared and not yet commercially available, and the site includes forward‑looking statements about future plans and potential extensions beyond ear diagnostics.
image: http://static1.squarespace.com/static/5dc1221b3dcabe3476e59c56/t/66b3fbce8ac03a2b65f9a992/1723071438917/OtoNexus+Medical+Technologies+Social+Logo.png?format=1500w
layout: provider
modified: '2026-12-18'
name: OtoNexus Medical Technologies
nav: Providers
network: true
overview: OtoNexus Medical Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Ultrasound, Otoscope, Diagnostic Device, Pediatric Care, and Antibiotic Stewardship.
random_paper: 21
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OtoNexus Medical Technologies Domain Security
  slug: otonexus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: otonexus
tags:
- Ultrasound
- Otoscope
- Diagnostic Device
- Pediatric Care
- Antibiotic Stewardship
website: https://otonexus.com
---
