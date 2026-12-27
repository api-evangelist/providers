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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/webai/security/webai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/webai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/webai/security/webai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.webai.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.webai.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.webai.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.webai.com/getting-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://support.webai.com
- group: company
  title: ''
  type: Blog
  url: https://www.webai.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.webai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.webai.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.webai.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.webai.com/changelogs/webai_changelog.md
- group: agent
  href: https://artifacts.apis.io/webai/llms/webai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/webai/terms/webai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/webai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/webai/privacy/webai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/webai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/webai/eligibility/webai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/webai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/webai/data-license/webai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/webai-data-license.yml
created: '2026-07-17'
description: webAI is a sovereign AI platform for building, owning, and connecting specialized intelligence that runs where your data lives. Instead of sending sensitive data to a centralized cloud, webAI lets organizations create and deploy custom AI models on their own local infrastructure with local orchestration, keeping data in place to reduce risk, lower latency, and make costs predictable across healthcare, manufacturing, finance, aviation, public sector, and retail. The platform spans Companion, Navigator, Runtime, webFrame, Network, and a CLI, and its first shipping product is a macOS desktop app for Apple Silicon Macs offering on-device Chat, Personas, Messages, Contacts, and Artifacts that can run fully offline.
image: https://www.webai.com/image/global/seo-main.webp
layout: provider
modified: '2026-07-21'
name: webAI
nav: Providers
network: true
overview: 'webAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, On-Device AI, Edge AI, and Sovereign AI.


  webAI''s developer surface includes documentation, getting-started guide, support, engineering blog, changelog, and 12 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 23.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.24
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
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 23.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/webai/webai-2026-09-02T170528.png
security:
- kind: domain-security
  name: webAI Domain Security
  slug: webai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: webAI Trust Center
  slug: webai-trust-center
  summary_line: SOC 2, ISO 27001
slug: webai
tags:
- Company
- Artificial Intelligence
- On-Device AI
- Edge AI
- Sovereign AI
- Machine Learning
- Privacy
- Local Inference
- macOS
website: https://www.webai.com
---
