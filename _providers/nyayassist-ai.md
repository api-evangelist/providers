---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- description: API for NyayAssist legal assistant platform
  name: NyayAssist API
  slug: nyayassist-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/nyayassist-ai/plans/nyayassist-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nyayassist-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nyayassist-ai/llms/nyayassist-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nyayassist-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/nyayassist-ai/hosts/nyayassist-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nyayassist-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/nyayassist-ai/vendors/nyayassist-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nyayassist-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.nyayassist.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nyayassist.ai/enterprise/get-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nyayassist.ai/
- group: auth
  href: https://artifacts.apis.io/nyayassist-ai/security/nyayassist-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nyayassist-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nyayassist.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://nyayassist.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nyayassist.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nyayassist.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://nyayassist.ai/resources?tab=blogs
created: '2026-11-20'
description: NyayAssist is an AI‑powered legal assistant designed for Indian lawyers and law students. It automates drafting, research, case tracking and workflow management, reducing repetitive tasks and improving efficiency. The platform offers subscription plans starting at ₹99 /month and enterprise solutions, aiming to modernise the Indian legal ecosystem with intelligent tools and integrated case management.
image: https://nyayassist.ai/logo_full.png
layout: provider
modified: '2026-11-20'
name: NyayAssist
nav: Providers
network: true
overview: 'NyayAssist is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Artificial Intelligence, India, Software-as-a-Service, and Law Students.


  NyayAssist''s developer surface includes support, getting-started guide, documentation, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: NyayAssist Plans Pricing
  plan_count: 2
  slug: nyayassist-ai-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 18.4
      score: 10.0
      weight: 0.15
    base: 20.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.27
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 19.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NyayAssist Domain Security
  slug: nyayassist-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nyayassist-ai
tags:
- Legal Tech
- Artificial Intelligence
- India
- Software-as-a-Service
- Law Students
website: https://nyayassist.ai/
---
