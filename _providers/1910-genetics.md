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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.1910.ai/news
- group: company
  title: ''
  type: Website
  url: https://www.1910.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.1910.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.1910.ai/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.1910.ai/contact-us
- group: auth
  href: https://artifacts.apis.io/1910-genetics/security/1910-genetics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1910-genetics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/1910-genetics/llms/1910-genetics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1910-genetics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/1910-genetics/terms/1910-genetics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/1910-genetics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/1910-genetics/privacy/1910-genetics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/1910-genetics-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/1910-genetics/ai-preferences/1910-genetics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/1910-genetics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/1910-genetics/data-license/1910-genetics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/1910-genetics-data-license.yml
created: '2026-07-17'
description: 1910 Genetics (now branded 1910) is an AI-native biotechnology company advancing small and large molecule drug discovery with a multimodal AI platform powered by high-throughput laboratory automation. Its ITO platform integrates computational data, wet-lab proxy biological data, and wet-lab ground-truth biological data to pursue "modality agnostic" drug discovery, alongside named AI models including PEGASUS (macrocyclic peptide discovery) and CANDID-CNS (CNS-penetration prediction). The company partners with pharma and technology organizations and offers co-engineering collaborations at the data, AI-model, compute, and interactive-tool levels. It is tracked in the API Evangelist network as a portfolio company of Playground Global. As of this profile the company publishes no public API, SDK, or developer documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/1910-genetics.png
layout: provider
modified: '2026-10-06'
name: 1910 Genetics
nav: Providers
network: true
overview: '1910 Genetics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineered Biology, Drug Discovery, Artificial Intelligence, and Biotechnology.


  1910 Genetics'' developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.2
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
screenshot: https://apis.io/screenshots/1910-genetics/1910-genetics-2026-07-25T181108.png
security:
- kind: domain-security
  name: 1910 Genetics Domain Security
  slug: 1910-genetics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: 1910-genetics
tags:
- Company
- Engineered Biology
- Drug Discovery
- Artificial Intelligence
- Biotechnology
- Machine Learning
- Life Sciences
- Laboratory Automation
website: https://www.1910.ai/
---
