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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Style Look Lab offers AI-powered virtual hairstyling and color analysis. No public machine‑readable API contract is available; the service is accessed via the web UI.
  name: Style Look Lab API
  slug: style-look-lab-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/stylelooklab-com/plans/stylelooklab-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stylelooklab-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/stylelooklab-com/llms/stylelooklab-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stylelooklab-com-llms.txt
- group: other
  href: https://artifacts.apis.io/stylelooklab-com/hosts/stylelooklab-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stylelooklab-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stylelooklab-com/vendors/stylelooklab-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stylelooklab-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://stylelooklab.com/hairstyleai/guides/buzz-cut-vs-bald
- group: auth
  href: https://artifacts.apis.io/stylelooklab-com/security/stylelooklab-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stylelooklab-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stylelooklab.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://stylelooklab.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stylelooklab.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stylelooklab.com/terms
- group: operate
  title: ''
  type: Contact
  url: https://stylelooklab.com/contact
coverage:
  checked: '2026-11-26'
  detail: The provider's documentation site is heavily JavaScript‑rendered, preventing machine‑readable OpenAPI or other contracts from being fetched.
  evidence:
  - status: 200
    url: https://stylelooklab.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Style Look Lab provides an AI-powered virtual hairstyling and color analysis platform. Users can upload a single photo and instantly see how different haircuts, colors, and styles would look on them. The service offers free basic try‑ons and paid detailed reports, covering hairstyle recommendations, color palettes, face‑shape analysis, and personalized style guidance. It also includes quizzes for seasonal color typing, skin tone, and body‑shape assessments, aiming to help users make informed grooming decisions.
image: https://stylelooklab.com/images/og/og-image.jpg
layout: provider
modified: '2026-11-25'
name: Style Look Lab
nav: Providers
network: true
overview: 'Style Look Lab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hairstyle AI, Color Analysis, Style Quiz, and Personal Style.


  Style Look Lab''s developer surface includes documentation, pricing, and 9 more developer resources.'
plans:
- name: Style Look Lab Plans Pricing
  plan_count: 4
  slug: stylelooklab-com-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Style Look Lab Domain Security
  slug: stylelooklab-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stylelooklab-com
tags:
- Hairstyle AI
- Color Analysis
- Style Quiz
- Personal Style
website: https://stylelooklab.com/
---
