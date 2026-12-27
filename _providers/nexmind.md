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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/nexmind/plans/nexmind-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexmind-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/nexmind/security/nexmind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexmind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexlaw.ai
- group: company
  title: ''
  type: Blog
  url: https://nexlaw.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://nexlaw.ai/pricing/
- group: operate
  title: ''
  type: Support
  url: https://nexlaw.ai/help-center/
- group: start
  title: ''
  type: Login
  url: https://platform.nexlaw.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nexlaw.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexlaw.ai/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/nexmind/terms/nexmind-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nexmind-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nexmind/privacy/nexmind-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nexmind-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nexmind/eligibility/nexmind-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nexmind-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nexmind/ai-preferences/nexmind-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nexmind-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nexmind/data-license/nexmind-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nexmind-data-license.yml
created: '2026-07-17'
description: NexMind (operating as NexLaw) is a legal AI platform for U.S. litigators and law firms, offering secure, hallucination-free AI that drafts, summarizes, and researches legal work up to 10x faster. Its products include NeXa (AI legal research and drafting assistant), ChronoVault (evidence centralization and automated case timelines), TrialPrep (trial preparation workspace for arguments and witness outlines), and a real-time Courtroom Assistant, with capabilities spanning citation-backed legal deep research, deposition and document analysis, case chronology building, legal memo drafting, and contract and breach analysis. NexLaw is a direct-to-user SaaS product; as of this enrichment pass it publishes no public developer API, SDK, or developer documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nexmind.png
layout: provider
modified: '2026-07-20'
name: NexMind
nav: Providers
network: true
overview: 'NexMind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal AI, Legal Research, and Artificial Intelligence.


  NexMind''s developer surface includes engineering blog, pricing, support, and 11 more developer resources.'
plans:
- name: NexMind Plans Pricing
  plan_count: 2
  slug: nexmind-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 20.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 19.6
  provenance: null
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
screenshot: https://apis.io/screenshots/nexmind/nexmind-2026-08-07T185153.png
security:
- kind: domain-security
  name: NexMind Domain Security
  slug: nexmind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nexmind
tags:
- Company
- Legal
- Legal AI
- Legal Research
- Artificial Intelligence
- Litigation
- Document Analysis
- Software-as-a-Service
website: https://nexlaw.ai
---
