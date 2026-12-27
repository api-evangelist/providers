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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/aivonic-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/aivonic-ai/llms/aivonic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aivonic-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/aivonic-ai/hosts/aivonic-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aivonic-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/aivonic-ai/vendors/aivonic-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aivonic-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.aivonic.ai/login
- group: auth
  href: https://artifacts.apis.io/aivonic-ai/security/aivonic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aivonic-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aivonic.ai/
- group: company
  title: ''
  type: Blog
  url: https://aivonic.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://aivonic.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aivonic.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aivonic.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://aivonic.ai/contact
- group: commercial
  href: https://artifacts.apis.io/aivonic-ai/terms/aivonic-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aivonic-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aivonic-ai/privacy/aivonic-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aivonic-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aivonic-ai/eligibility/aivonic-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aivonic-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aivonic-ai/data-license/aivonic-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aivonic-ai-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No public API documentation or machine-readable spec was found on any owned host.
  evidence:
  - status: 200
    url: https://aivonic.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Aivonic Labs is a Swedish AI development company founded in 2025. We build AI agents, voice AI agents, automation solutions, and custom AI systems for businesses worldwide, offering platforms with voice capabilities in 29 languages, infinite memory, and the SAGE protocol for trust-based autonomy.
image: https://aivonic.ai/images/aivonic_logo_white_transparent.png
layout: provider
modified: '2026-11-01'
name: Aivonic Labs
nav: Providers
network: true
overview: 'Aivonic Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Voice AI, Software-as-a-Service, and Sweden.


  Aivonic Labs'' developer surface includes engineering blog, pricing, support, and 13 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 17.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.8
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aivonic-ai/aivonic-ai-2026-12-08T191827.png
security:
- kind: domain-security
  name: Aivonic Labs Domain Security
  slug: aivonic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aivonic-ai
tags:
- Artificial Intelligence
- Automation
- Voice AI
- Software-as-a-Service
- Sweden
website: https://aivonic.ai/
---
