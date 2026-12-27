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
  href: https://artifacts.apis.io/ambio/hosts/ambio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ambio-hosts.yml
- group: other
  href: https://artifacts.apis.io/ambio/vendors/ambio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ambio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ambio/security/ambio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ambio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ambiomaterials.com/
- group: company
  title: ''
  type: About
  url: https://www.ambiomaterials.com/en/about-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.ambiomaterials.com/en/press
- group: start
  title: ''
  type: Login
  url: https://app.ambiomaterials.com/en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/6ac63f37438fed4097ca5291/6ac63f37438fed4097ca531d_General%20Terms%20and%20Conditions.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/6ac63f37438fed4097ca5291/6ac8e74685e0225200b1e0ec_Ambio%20group%20-%20Privacy%20policy.docx.pdf
- group: company
  title: ''
  type: Impressum
  url: https://www.ambiomaterials.com/de/impressum
created: '2026-12-09'
description: 'Ambio (Ambio Oy, Helsinki, Finland, with Ambio GmbH in Berlin) supplies recycled plastics to plastic converters across Europe. It describes itself as an AI-native, end-to-end procurement solution: it qualifies recycled grades such as rLDPE, rHDPE, rPP, rABS, rPA, rPC, rPS and rPVC, tests each delivery against a converter''s production requirements, keeps structured batch-level quality data, and matches and quotes materials through its web app. It also works with recyclers as a sales channel. No public developer API or documentation was found on its site.'
image: https://cdn.prod.website-files.com/6ac63f37438fed4097ca5291/6accedde1a9a5f1b7323bd69_ambio-opengraph-en.png
layout: provider
modified: '2026-12-09'
name: Ambio
nav: Providers
network: true
overview: Ambio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recycled Plastics, Procurement, Circular Economy, and Materials.
plans:
- name: Ambio Plans Pricing
  plan_count: 0
  slug: ambio-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Ambio Rate Limits
  slug: ambio-rate-limits
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.81
  coverage:
    artifact_dirs: 10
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
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ambio Domain Security
  slug: ambio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ambio
tags:
- Company
- Recycled Plastics
- Procurement
- Circular Economy
- Materials
- Manufacturing
- Supply Chain
website: https://www.ambiomaterials.com/
---
