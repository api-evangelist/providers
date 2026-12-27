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
- group: agent
  href: https://artifacts.apis.io/intellithing/llms/intellithing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intellithing-llms.txt
- group: other
  href: https://artifacts.apis.io/intellithing/hosts/intellithing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intellithing-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intellithing.tech/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intellithing.tech/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/intellithing/security/intellithing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intellithing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intellithing.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.intellithing.tech
- group: company
  title: ''
  type: Blog
  url: https://intellithing.tech/blogs/
- group: commercial
  href: https://artifacts.apis.io/intellithing/terms/intellithing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/intellithing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/intellithing/privacy/intellithing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intellithing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/intellithing/eligibility/intellithing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/intellithing-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/intellithing/data-license/intellithing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/intellithing-data-license.yml
created: '2026-10-20'
description: INTELLITHING provides an enterprise LLM operating layer, offering tools and APIs to integrate large language models into business workflows. The platform focuses on model management, prompt engineering, security, and compliance, enabling organizations to deploy, monitor, and scale AI applications across various domains. It emphasizes enterprise-grade features such as access controls, audit logging, and customizable pipelines, positioning itself as a comprehensive solution for AI-driven operations.
image: https://intellithing.tech/wp-content/uploads/2025/12/mainvid-slowdownn.gif
layout: provider
modified: '2026-10-20'
name: INTELLITHING
nav: Providers
network: true
overview: 'INTELLITHING is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise, LLM, and Platform.


  INTELLITHING''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.99
  coverage:
    artifact_dirs: 15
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
  previous_composite: 12.0
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/intellithing/intellithing-2026-11-03T133924.png
security:
- kind: domain-security
  name: INTELLITHING Domain Security
  slug: intellithing-domain-security
  summary_line: TLSv1.3 · DMARC
slug: intellithing
tags:
- Company
- Artificial Intelligence
- Enterprise
- LLM
- Platform
website: https://intellithing.tech/
---
