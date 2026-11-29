---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
  href: https://artifacts.apis.io/getfacereport/plans/getfacereport-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getfacereport-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getfacereport/llms/getfacereport-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getfacereport-llms.txt
- group: other
  href: https://artifacts.apis.io/getfacereport/hosts/getfacereport-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getfacereport-hosts.yml
- group: other
  href: https://artifacts.apis.io/getfacereport/vendors/getfacereport-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getfacereport-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sing1ee
- group: auth
  href: https://artifacts.apis.io/getfacereport/security/getfacereport-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getfacereport-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getfacereport.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://getfacereport.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getfacereport.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getfacereport.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://getfacereport.com/guide
coverage:
  checked: '2026-11-08'
  detail: The provider's documentation pages are rendered via JavaScript (Next.js) and contain no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://getfacereport.com/guide
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Get Face Report offers on‑device facial analysis that scans a photo to evaluate proportions, symmetry and shape, then generates a personal style plan. Users can start with a free scan, explore detailed reports on face shape, symmetry, golden ratio, and receive hairstyle recommendations. The service emphasizes privacy by performing analysis locally in the browser and does not store images. Pricing includes a free tier and paid plans for deeper AI‑driven reports.
image: https://getfacereport.com/og-image.png
layout: provider
modified: '2026-11-08'
name: Get Face Report
nav: Providers
network: true
overview: 'Get Face Report is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Facial Analysis, AI Styling, Personal Reports, On-Device, and Privacy.


  Get Face Report''s developer surface includes pricing, documentation, and 9 more developer resources.'
plans:
- name: Get Face Report Plans Pricing
  plan_count: 2
  slug: getfacereport-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 16.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.8
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.5
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Get Face Report Domain Security
  slug: getfacereport-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getfacereport
tags:
- Facial Analysis
- AI Styling
- Personal Reports
- On-Device
- Privacy
website: https://getfacereport.com/
---
