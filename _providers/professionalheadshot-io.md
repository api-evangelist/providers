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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/professionalheadshot-io/plans/professionalheadshot-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/professionalheadshot-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/professionalheadshot-io/llms/professionalheadshot-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/professionalheadshot-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/professionalheadshot-io/well-known/professionalheadshot-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/professionalheadshot-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/professionalheadshot-io/hosts/professionalheadshot-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/professionalheadshot-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/professionalheadshot-io/vendors/professionalheadshot-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/professionalheadshot-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/professionalheadshot-io/security/professionalheadshot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/professionalheadshot-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://professionalheadshot.io/
- group: docs
  title: ''
  type: Documentation
  url: https://professionalheadshot.io/about
- group: docs
  title: ''
  type: APIReference
  url: https://professionalheadshot.io/api-docs
- group: operate
  title: ''
  type: Support
  url: https://professionalheadshot.io/contact
- group: company
  title: ''
  type: Blog
  url: https://professionalheadshot.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://professionalheadshot.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://professionalheadshot.io/privacy
coverage:
  checked: '2026-11-22'
  detail: Documentation exists but no OpenAPI/AsyncAPI/GraphQL spec could be retrieved from any known host.
  evidence:
  - status: 0
    url: https://api.professionalheadshot.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Professional Headshot.io provides an AI-powered platform that generates studio-quality professional headshots from everyday selfies. Users upload multiple casual photos, select industry‑specific styles and backgrounds, and receive a set of polished headshots within minutes. The service targets job seekers, recruiters, and professionals needing a polished image for profiles, resumes, and corporate branding, offering a 7‑day money‑back guarantee and a free tier.
image: https://media.professionalheadshot.io/assets/og-image.webp
layout: provider
modified: '2026-11-21'
name: Professional Headshot.io
nav: Providers
network: true
overview: 'Professional Headshot.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Photography, Software-as-a-Service, Recruiting, and Image Processing.


  Professional Headshot.io''s developer surface includes documentation, API reference, support, engineering blog, and 9 more developer resources.'
plans:
- name: Professional Headshot.io Plans Pricing
  plan_count: 3
  slug: professionalheadshot-io-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 18.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.81
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Professional Headshot.io Domain Security
  slug: professionalheadshot-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: professionalheadshot-io
tags:
- Artificial Intelligence
- Photography
- Software-as-a-Service
- Recruiting
- Image Processing
website: https://professionalheadshot.io/
---
