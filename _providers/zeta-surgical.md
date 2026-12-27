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
- group: other
  href: https://artifacts.apis.io/zeta-surgical/hosts/zeta-surgical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zeta-surgical-hosts.yml
- group: other
  href: https://artifacts.apis.io/zeta-surgical/vendors/zeta-surgical-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zeta-surgical-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.zetasurgical.com/news-and-publications
- group: other
  title: ''
  type: Leadership
  url: https://www.zetasurgical.com/team
- group: company
  title: ''
  type: Website
  url: https://www.zetasurgical.com/
- group: auth
  href: https://artifacts.apis.io/zeta-surgical/security/zeta-surgical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeta-surgical-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zetasurgical.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zetasurgical.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.zetasurgical.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zeta-surgical/
coverage:
  checked: '2026-12-24'
  detail: zetasurgical.com is a Webflow marketing site for the ZETA cranial/TMS navigation device whose sitemap lists only product, clinical, team and news pages, with no developer docs, API host contract, package or MCP surface, and its GitHub org zeta-surgical has zero public repos.
  evidence:
  - status: 200
    url: https://www.zetasurgical.com/sitemap.xml
  - status: 200
    url: https://www.zetasurgical.com/technology
  - status: 200
    url: https://github.com/zeta-surgical
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Zeta Surgical, Inc. is a medical technology company that develops image‑guided navigation and robotic systems for brain surgery and neuromodulation. Its ZETA Cranial Navigation System provides real‑time, frameless navigation for procedures such as external ventricular drain placement, brain biopsy, tumor resection, and transcranial magnetic stimulation. The system is intended for use by surgeons and clinicians in operating rooms, interventional suites, emergency settings, and ambulatory centers without requiring cranial pins or general anesthesia.
image: https://cdn.prod.website-files.com/688dbaa8ccef389193013f05/6aec56bf949a22ee7642cb43_open%20graph.png
layout: provider
modified: '2026-12-24'
name: ZETA Surgical
nav: Providers
network: true
overview: 'ZETA Surgical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Neuronavigation, Brain Surgery, Neuromodulation, Surgical Navigation, and Transcranial Magnetic Stimulation.


  ZETA Surgical''s developer surface includes support and 9 more developer resources.'
plans:
- name: ZETA Surgical Plans Pricing
  plan_count: 0
  slug: zeta-surgical-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: ZETA Surgical Rate Limits
  slug: zeta-surgical-rate-limits
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 9.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.04
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ZETA Surgical Domain Security
  slug: zeta-surgical-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zeta-surgical
tags:
- Neuronavigation
- Brain Surgery
- Neuromodulation
- Surgical Navigation
- Transcranial Magnetic Stimulation
website: https://www.zetasurgical.com/
---
