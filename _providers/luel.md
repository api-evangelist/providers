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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/luel/security/luel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.luel.ai/
- group: start
  title: ''
  type: SignUp
  url: https://www.luel.ai/signup
- group: company
  title: ''
  type: Blog
  url: https://www.luel.ai/resources/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.luel.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.luel.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/luel
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/luel
- group: company
  title: ''
  type: Twitter
  url: https://x.com/luelcompany
- group: commercial
  href: https://artifacts.apis.io/luel/terms/luel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/luel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/luel/privacy/luel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/luel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/luel/eligibility/luel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/luel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/luel/ai-preferences/luel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/luel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/luel/data-license/luel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/luel-data-license.yml
created: '2026-07-17'
description: Luel is a two-sided marketplace and multi-modal data lab for AI training data, connecting companies that need high-quality, rights-cleared datasets with verified contributors who supply and license on-demand video, audio, and image data. Contributors can earn money by submitting media from their own devices (for example, footage from their camera roll) or by completing requested data tasks, while buyers purchase premium, curated, rights-cleared multimodal datasets from the Luel catalog. Positioned as "the frontier of data," Luel powers the foundations of machine perception through a proprietary, continuous data engine. The company is backed by Y Combinator, General Catalyst, and Lightspeed Venture Partners. Luel does not currently publish a public API, SDK, or developer documentation surface.
image: https://www.luel.ai/luel-logo.svg
layout: provider
modified: '2026-07-20'
name: Luel
nav: Providers
network: true
overview: 'Luel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Training Data, and Data Marketplace.


  Luel''s developer surface includes signup flow, engineering blog, support, and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.03
      facet: regulatory
      mean: 17.9
      score: 11.0
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.71
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/luel/luel-2026-07-25T225648.png
security:
- kind: domain-security
  name: Luel Domain Security
  slug: luel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: luel
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Training Data
- Data Marketplace
- Multi-Modal
- Video
- Audio
- Data Licensing
website: https://www.luel.ai/
---
