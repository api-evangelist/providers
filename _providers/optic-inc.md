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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/optic-inc/hosts/optic-inc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/optic-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/optic-inc/vendors/optic-inc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/optic-inc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/optic-inc/security/optic-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optic-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bioptic.io
- group: company
  title: ''
  type: Blog
  url: https://www.bioptic.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bioptic.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bioptic.io/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: optic.inc redirects to bioptic.io, a Webflow marketing site for scoped pharma research engagements (contact form only) with no API docs, llms.txt, OpenAPI, SDK on npm/PyPI, or GitHub org.
  evidence:
  - status: 200
    url: https://www.optic.inc/
  - status: 200
    url: https://www.bioptic.io/platform
  - status: 404
    url: https://www.bioptic.io/llms.txt
  - status: 404
    url: https://www.bioptic.io/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: BIOPTIC, part of Optic, Inc., provides AI‑assisted research services for pharmaceutical companies and investors. It helps pharma teams evaluate drug assets, track competitors, and plan product launches using AI agents that gather evidence, which is then reviewed by pharma experts.
image: https://cdn.prod.website-files.com/6a75a5720746a2cab11624e1/6a8e9194b37e4be48b33cd34_Bioptic%20OG%20Image.png
layout: provider
modified: '2026-12-23'
name: BIOPTIC
nav: Providers
network: true
overview: 'BIOPTIC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharma AI, Asset Scouting, Competitive Intelligence, Launch Planning, and Due Diligence.


  BIOPTIC''s developer surface includes engineering blog and 6 more developer resources.'
plans:
- name: BIOPTIC Plans Pricing
  plan_count: 0
  slug: optic-inc-plans-pricing
random_paper: 22
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.04
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BIOPTIC Domain Security
  slug: optic-inc-domain-security
  summary_line: TLSv1.3 · HSTS
slug: optic-inc
tags:
- Pharma AI
- Asset Scouting
- Competitive Intelligence
- Launch Planning
- Due Diligence
- Research Platform
website: https://www.bioptic.io
---
