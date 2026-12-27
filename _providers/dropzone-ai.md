---
access_model:
  confidence: low
  label: Free · Requires approval
  onboarding: approval
  pricing: free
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Dropzone AI's primary "API surface" is its catalog of 90+ outbound integrations to SIEM, EDR/XDR, identity, cloud, and threat intel tools. The autonomous SOC analyst consumes alerts and enrichment dat
  name: Dropzone AI Platform Integrations
  slug: platform-integrations
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/dropzone-ai/security/dropzone-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dropzone-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dropzone-ai/security/dropzone-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dropzone-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dropzone.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dropzone.ai/
- group: build
  title: ''
  type: Integrations
  url: https://www.dropzone.ai/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dropzoneai
- group: commercial
  href: https://artifacts.apis.io/dropzone-ai/plans/dropzone-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dropzone-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dropzone-ai/rate-limits/dropzone-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dropzone-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dropzone-ai/finops/dropzone-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/dropzone-ai-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.dropzone.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.dropzone.ai/blog
created: '2026-05-23'
description: Dropzone AI delivers an Agentic SOC platform built around an autonomous AI SOC Analyst that handles tier-1 alert triage and threat hunting 24/7. The platform ships pre-trained, is coachable in natural language, and connects via secure APIs to 90+ existing security tools (SIEM, EDR/XDR, identity, cloud, threat intel). Dropzone does not publish a customer-facing REST API; integration is delivered through its outbound connectors and partner program.
finops:
- has_sources: false
  method: generated
  name: Dropzone AI Finops
  primary_unit: ''
  service_category: API
  slug: dropzone-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dropzone-ai.png
layout: provider
modified: '2026-05-23'
name: Dropzone AI
nav: Providers
network: true
overview: 'Dropzone AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, SOC, AI Agents, Autonomous, and triage.


  Dropzone AI''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Dropzone AI Plans Pricing
  plan_count: 1
  slug: dropzone-ai-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: Dropzone AI Rate Limits
  slug: dropzone-ai-rate-limits
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 11.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dropzone-ai/dropzone-ai-2026-06-20T180248.png
security:
- kind: domain-security
  name: Dropzone AI Domain Security
  slug: dropzone-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dropzone AI Vulnerability Disclosure
  slug: dropzone-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: dropzone-ai
tags:
- Security
- SOC
- AI Agents
- Autonomous
- triage
- SIEM
- Endpoint Detection and Response
- XDR
- Gated
website: https://www.dropzone.ai/
---
