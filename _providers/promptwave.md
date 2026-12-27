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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/promptwave/security/promptwave-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/promptwave-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/promptwave/hosts/promptwave-hosts.yml
  title: ''
  type: Hosts
  url: hosts/promptwave-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://promptwave.ai/Identity/Account/Register
- group: commercial
  title: ''
  type: Pricing
  url: https://promptwave.ai/prompts/1220/pricing-strategies
- group: auth
  href: https://artifacts.apis.io/promptwave/security/promptwave-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/promptwave-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/promptwave/security/promptwave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptwave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://promptwave.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://promptwave.ai/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://promptwave.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://promptwave.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://promptwave.ai/contact
- group: commercial
  href: https://artifacts.apis.io/promptwave/terms/promptwave-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/promptwave-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/promptwave/privacy/promptwave-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/promptwave-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/promptwave/eligibility/promptwave-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/promptwave-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/promptwave/data-license/promptwave-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/promptwave-data-license.yml
created: '2026-10-18'
description: PromptWave AI is a web platform that enables users to save, organize, share, and explore AI prompts across various models. It offers a community-driven marketplace where creators can publish prompts, discover new ideas, and collaborate. Features include prompt collections, AI‑generated content, and tools for customizing prompts for scientific papers, image generation, and more. The service aims to boost AI productivity by simplifying prompt management and fostering a vibrant ecosystem of prompt engineers and enthusiasts.
image: https://promptwave.ai/img/presentation-promptwave-ai-1920-1080-light.png
layout: provider
modified: '2026-10-18'
name: PromptWave AI
nav: Providers
network: true
overview: 'PromptWave AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Prompt Engineering, Community, and Productivity.


  PromptWave AI''s developer surface includes signup flow, pricing, documentation, support, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 17.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.48
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 18.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/promptwave/promptwave-2026-11-03T141623.png
security:
- kind: domain-security
  name: PromptWave AI Domain Security
  slug: promptwave-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PromptWave AI Vulnerability Disclosure
  slug: promptwave-vulnerability-disclosure
  summary_line: no policy recorded
slug: promptwave
tags:
- Company
- Artificial Intelligence
- Prompt Engineering
- Community
- Productivity
website: https://promptwave.ai/
---
