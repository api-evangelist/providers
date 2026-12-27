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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/celestialai/plans/celestialai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/celestialai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/celestialai/hosts/celestialai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/celestialai-hosts.yml
- group: other
  href: https://artifacts.apis.io/celestialai/vendors/celestialai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/celestialai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://celestiai.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://celestiai.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://celestiai.co/pricing
- group: start
  title: ''
  type: Login
  url: https://celestiai.co/login
- group: company
  title: ''
  type: Blog
  url: https://celestiai.co/blog
- group: auth
  href: https://artifacts.apis.io/celestialai/security/celestialai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celestialai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://celestiai.co
- group: commercial
  href: https://artifacts.apis.io/celestialai/terms/celestialai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/celestialai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/celestialai/privacy/celestialai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/celestialai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/celestialai/eligibility/celestialai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/celestialai-eligibility.yml
coverage:
  checked: '2026-10-07'
  detail: No machine‑readable API specification was found on the provider’s site or API host.
  evidence:
  - status: 200
    url: https://celestiai.co
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: Celestialai provides AI-driven short-form video creation tools, enabling rapid generation of marketing content with automated scripting, voiceovers, and editing in multiple languages. The platform offers a web interface for users to input product details or media, then leverages AI to produce tailored video ads. Acquired by Marvell, Celestialai integrates into broader AI accelerator offerings, targeting enterprises seeking scalable content generation solutions.
image: https://k1r3ok.celestiai.co/api/files/5pqsx3ttp47j2h1/6tw81ej58q7awxx/celestiai_aZRAcLOae8.jpg
layout: provider
modified: '2026-10-07'
name: Celestialai
nav: Providers
network: true
overview: 'Celestialai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Content, Short-Form Video, Content Calendar, and Voice Cloning.


  Celestialai''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Celestialai Plans Pricing
  plan_count: 6
  slug: celestialai-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 17.9
      score: 8.2
      weight: 0.15
    base: 18.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.4
  coverage:
    artifact_dirs: 12
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 17.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/celestialai/celestialai-2026-11-03T123608.png
security:
- kind: domain-security
  name: Celestialai Domain Security
  slug: celestialai-domain-security
  summary_line: TLSv1.3
slug: celestialai
tags:
- AI Content
- Short-Form Video
- Content Calendar
- Voice Cloning
website: https://celestiai.co
---
