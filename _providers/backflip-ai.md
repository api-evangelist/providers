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
api_count: 1
apis:
- description: API documentation hosted on Notion, but no machine-readable spec discovered.
  name: Backflip AI API
  slug: backflip-ai-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/backflip-ai/well-known/backflip-ai-clarity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/backflip-ai-clarity-security.txt
- group: build
  href: https://artifacts.apis.io/backflip-ai/integrations/backflip-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/backflip-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/backflip-ai/vendors/backflip-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/backflip-ai-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/backflip-ai/plans/backflip-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/backflip-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: auth
  href: https://artifacts.apis.io/backflip-ai/well-known/backflip-ai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/backflip-ai-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/backflip-ai/well-known/backflip-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/backflip-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/backflip-ai/hosts/backflip-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/backflip-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.backflip.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.backflip.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.backflip.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.backflip.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.backflip.ai/
- group: auth
  href: https://artifacts.apis.io/backflip-ai/security/backflip-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/backflip-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/backflip-ai/security/backflip-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backflip-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.backflip.ai/
- group: commercial
  href: https://artifacts.apis.io/backflip-ai/terms/backflip-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/backflip-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/backflip-ai/privacy/backflip-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/backflip-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/backflip-ai/eligibility/backflip-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/backflip-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/backflip-ai/ai-preferences/backflip-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/backflip-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/backflip-ai/data-license/backflip-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/backflip-ai-data-license.yml
coverage:
  checked: '2026-09-27'
  detail: Documentation at https://docs.backflip.ai/ is a Notion page rendered via JavaScript, providing no machine-readable spec.
  evidence:
  - status: 200
    url: https://docs.backflip.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Backflip AI provides an AI copilot for 3D design, enabling users to create parametric CAD models with full feature trees directly in their favorite CAD packages. The platform aims to lower the steep learning curve of traditional CAD tools by offering a foundation model that generates editable designs, supporting rapid prototyping and engineering workflows for creators and professionals alike.
image: https://framerusercontent.com/images/KNEZi754kT1xbGEw12mNxFWRlU.png
layout: provider
modified: '2026-09-27'
name: Backflip Ai
nav: Providers
network: true
overview: 'Backflip Ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, CAD, 3D Design, Automation, and Platform.


  Backflip Ai''s developer surface includes pricing, engineering blog, documentation, and 18 more developer resources.'
plans:
- name: Backflip Ai Plans Pricing
  plan_count: 4
  slug: backflip-ai-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 23.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.18
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 24.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/backflip-ai/backflip-ai-2026-10-11T101430.png
security:
- kind: domain-security
  name: Backflip Ai Domain Security
  slug: backflip-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Backflip Ai Vulnerability Disclosure
  slug: backflip-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: backflip-ai
tags:
- Artificial Intelligence
- CAD
- 3D Design
- Automation
- Platform
website: https://www.backflip.ai/
---
