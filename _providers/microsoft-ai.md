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
api_count: 1
apis:
- description: Azure AI Services provide a collection of AI models and APIs for language, vision, speech, and decision making, accessible via Microsoft Azure.
  name: Azure AI Services
  slug: azure-ai-services
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/microsoft-ai/llms/microsoft-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/microsoft-ai/hosts/microsoft-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-ai/vendors/microsoft-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://microsoft.ai/models/terms/
- group: company
  title: ''
  type: Newsroom
  url: https://microsoft.ai/news/mai-voice-2/
- group: company
  title: ''
  type: Blog
  url: https://microsoft.ai/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/en-us/
- group: auth
  href: https://artifacts.apis.io/microsoft-ai/security/microsoft-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://microsoft.ai
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/ai-services/
coverage:
  checked: '2026-12-14'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://learn.microsoft.com/en-us/azure/ai-services/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Microsoft AI is a division of Microsoft focused on delivering artificial intelligence services, models, and tools across cloud, productivity, and developer platforms. It provides APIs for language, vision, speech, and custom model creation, enabling enterprises and developers to integrate advanced AI capabilities into applications. The site offers documentation, privacy controls, and data management features for its AI services.
image: https://microsoft.ai/wp-content/themes/wp-base-theme/images/social.jpg
layout: provider
modified: '2026-12-14'
name: Microsoft AI
nav: Providers
network: true
overview: 'Microsoft AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Cloud, Platform, Services, and Microsoft.


  Microsoft AI''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    base: 12.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Microsoft AI Domain Security
  slug: microsoft-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: microsoft-ai
tags:
- Artificial Intelligence
- Cloud
- Platform
- Services
- Microsoft
website: https://microsoft.ai
---
