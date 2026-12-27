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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/tenex-ai/security/tenex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenex-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tenex.ai/
- group: agent
  href: https://artifacts.apis.io/tenex-ai/llms/tenex-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tenex-ai-llms.txt
- group: company
  title: ''
  type: About
  url: https://tenex.ai/about-us/
- group: company
  title: ''
  type: Blog
  url: https://tenex.ai/blog/
- group: other
  title: ''
  type: Resources
  url: https://tenex.ai/resources/
- group: company
  title: ''
  type: News
  url: https://tenex.ai/news/
- group: company
  title: ''
  type: Careers
  url: https://tenex.ai/careers/
- group: operate
  title: ''
  type: Support
  url: https://tenex.ai/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tenex.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tenex.ai/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tenex-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/TENEXai
- group: commercial
  href: https://artifacts.apis.io/tenex-ai/terms/tenex-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tenex-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tenex-ai/privacy/tenex-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tenex-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tenex-ai/eligibility/tenex-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tenex-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tenex-ai/data-license/tenex-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tenex-ai-data-license.yml
created: '2026-07-17'
description: TENEX.AI is an AI-native, human-led Managed Detection and Response (MDR) provider that fuses agentic AI, automation, and elite human security analysts to run security operations at scale. Its platform triages every alert and investigates every threat, orchestrating workflows across 300+ security tools to deliver faster detection, high-fidelity triage, and autonomous response with human guardrails for Fortune 500 and Global 2000 enterprises. Backed by Andreessen Horowitz (a16z), Crosspoint Capital, and Shield Capital, TENEX.AI operates as a managed cybersecurity service rather than a public developer API platform; as of this enrichment pass it publishes no developer API, SDKs, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tenex-ai.png
layout: provider
modified: '2026-07-21'
name: Tenex AI
nav: Providers
network: true
overview: 'Tenex AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Security Operations, Managed Detection and Response, and MDR.


  Tenex AI''s developer surface includes engineering blog, product news, support, and 14 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.31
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
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tenex-ai/tenex-ai-2026-09-02T163057.png
security:
- kind: domain-security
  name: Tenex AI Domain Security
  slug: tenex-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tenex-ai
tags:
- Company
- Cybersecurity
- Security Operations
- Managed Detection and Response
- MDR
- SOC
- Artificial Intelligence
- AI Agents
- Threat Detection
website: https://tenex.ai/
---
