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
  type: Website
  url: https://aizome.ai
- group: company
  title: ''
  type: Blog
  url: https://aizome.ai/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aizome.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aizome.ai/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aizome.ai/
- group: auth
  href: https://artifacts.apis.io/aizome/security/aizome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aizome-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aizome/terms/aizome-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aizome-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aizome/privacy/aizome-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aizome-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aizome/eligibility/aizome-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aizome-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aizome/ai-preferences/aizome-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aizome-ai-preferences.yml
created: '2026-07-17'
description: 'Aizome is an enterprise AI agent security and governance platform that makes autonomous AI agents accountable through identity-led access control and intent validation. Its platform follows a three-step model: Discover (map every AI agent in the enterprise, including undocumented ones), Assess Risk (score agents by data access, functionality, and behavior), and Control and Govern (enforce policy through identity-led governance and intent interception before execution). Aizome inherits agent identity from users scoped to specific tasks and integrates with existing enterprise identity systems such as Okta, Microsoft Entra, and SailPoint rather than replacing them. It targets enterprise workflow automation use cases including billing, talent reviews, contract monitoring, and customer service. Aizome is backed by Norwest Venture Partners. No public API, developer portal, or OpenAPI specification is published at this time.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aizome.png
layout: provider
modified: '2026-07-17'
name: Aizome
nav: Providers
network: true
overview: 'Aizome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, AI Agents, Identity and Access, and Governance.


  Aizome''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.3
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aizome/aizome-2026-07-25T195524.png
security:
- kind: domain-security
  name: Aizome Domain Security
  slug: aizome-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aizome
tags:
- Company
- Security
- AI Agents
- Identity and Access
- Governance
- Compliance
- Agent Security
- Enterprise AI
website: https://aizome.ai
---
