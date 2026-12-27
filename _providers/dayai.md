---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/dayai/plans/dayai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dayai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://day.ai/trust
- group: agent
  href: https://artifacts.apis.io/dayai/llms/dayai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dayai-llms.txt
- group: agent
  href: https://artifacts.apis.io/dayai/well-known/dayai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dayai-well-known.yml
- group: other
  href: https://artifacts.apis.io/dayai/hosts/dayai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dayai-hosts.yml
- group: other
  href: https://artifacts.apis.io/dayai/vendors/dayai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dayai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dayai/security/dayai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dayai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dayai/security/dayai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dayai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://day.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://day.ai/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://day.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/day-ai/day-ai-sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://day.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://day.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://day.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://day.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/dayai/terms/dayai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dayai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dayai/privacy/dayai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dayai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dayai/compliance/dayai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dayai-compliance.yml
- group: other
  href: https://artifacts.apis.io/dayai/eligibility/dayai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dayai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dayai/ai-preferences/dayai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dayai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dayai/data-license/dayai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dayai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/day-ai/gtm-brain
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/day-ai/company-brain-evaluation
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/day-ai/the-revenue-oriented-product-team
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/day-ai/linear-setup
created: '2026-10-23'
description: Day.ai provides an AI-powered platform that helps businesses automate and optimize their daily operations through intelligent assistants, workflow automation, and data-driven insights. Leveraging large language models, the service offers natural language interfaces, task scheduling, and integration with existing enterprise tools, enabling teams to streamline processes, improve productivity, and make informed decisions based on real-time analytics. The company focuses on delivering scalable, secure, and customizable AI solutions for a wide range of industries, from finance to healthcare.
image: https://day.ai/og-image.png
layout: provider
modified: '2026-10-23'
name: Day.ai
nav: Providers
network: true
overview: 'Day.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Enterprise, Productivity, and Platform.


  Day.ai''s developer surface includes documentation, API reference, getting-started guide, pricing, and 22 more developer resources.'
plans:
- name: Day.ai Plans Pricing
  plan_count: 5
  slug: dayai-plans-pricing
random_paper: 0
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 30.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.65
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dayai/dayai-2026-11-03T130330.png
security:
- kind: domain-security
  name: Day.ai Domain Security
  slug: dayai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Day.ai Trust Center
  slug: dayai-trust-center
  summary_line: SOC 2
slug: dayai
tags:
- Artificial Intelligence
- Automation
- Enterprise
- Productivity
- Platform
website: https://day.ai/
---
