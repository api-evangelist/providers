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
api_count: 1
apis:
- description: API for SophontAI medical AI platform, as documented on the developer portal.
  name: SophontAI API
  slug: sophontai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/sophontai-com/hosts/sophontai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sophontai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sophontai-com/vendors/sophontai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sophontai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sophont.med/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sophont.med/privacy/
- group: company
  title: ''
  type: Blog
  url: https://sophont.med/blog/
- group: auth
  href: https://artifacts.apis.io/sophontai-com/security/sophontai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sophontai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sophont.med/
- group: commercial
  href: https://artifacts.apis.io/sophontai-com/terms/sophontai-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sophontai-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sophontai-com/privacy/sophontai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sophontai-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sophontai-com/eligibility/sophontai-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sophontai-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sophontai-com/ai-preferences/sophontai-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sophontai-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sophontai-com/data-license/sophontai-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sophontai-com-data-license.yml
coverage:
  checked: '2026-10-26'
  detail: Documentation is only available via a JavaScript‑rendered portal at https://sophont.med/docs, which yields no machine‑readable spec.
  evidence:
  - status: 200
    url: https://sophont.med/docs
  - status: 0
    url: https://api.sophontai.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-25'
description: Sophont builds medical AI, including Holon‑S1 for spatial gene‑expression prediction from routine pathology, open foundation models, and benchmarks. The company focuses on open medical superintelligence, offering research, tools, and collaborations to advance healthcare AI.
image: https://sophont.med/assets/generated/hero-medical-ai-bg.webp
layout: provider
modified: '2026-10-25'
name: Sophontai
nav: Providers
network: true
overview: 'Sophontai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Medical, Healthcare, Open Source, and Superintelligence.


  Sophontai''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 12.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.83
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sophontai-com/sophontai-com-2026-11-03T143528.png
security:
- kind: domain-security
  name: Sophontai Domain Security
  slug: sophontai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sophontai-com
tags:
- Artificial Intelligence
- Medical
- Healthcare
- Open Source
- Superintelligence
website: https://sophont.med/
---
