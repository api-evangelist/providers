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
  href: https://artifacts.apis.io/gocascade-ai/llms/gocascade-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gocascade-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/gocascade-ai/hosts/gocascade-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gocascade-ai-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://gocascade.ai/platform/security/
- group: auth
  href: https://artifacts.apis.io/gocascade-ai/security/gocascade-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gocascade-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gocascade.ai/
- group: company
  title: ''
  type: AboutUs
  url: https://gocascade.ai/about-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gocascade.ai/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gocascade.ai/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://gocascade.ai/resources/blog/
- group: operate
  title: ''
  type: Support
  url: https://gocascade.ai/support/
- group: operate
  title: ''
  type: Contact
  url: https://gocascade.ai/contact/
- group: commercial
  href: https://artifacts.apis.io/gocascade-ai/terms/gocascade-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gocascade-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gocascade-ai/privacy/gocascade-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gocascade-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gocascade-ai/eligibility/gocascade-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gocascade-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gocascade-ai/ai-preferences/gocascade-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gocascade-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gocascade-ai/data-license/gocascade-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gocascade-ai-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://gocascade.ai/
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Cascade AI provides an AI‑native operating layer for IT and HR shared services, enabling enterprises to automate and govern requests across workflows, integrations, and security. The platform offers a Cascade Agent Harness for governed AI, workflow agents, and extensive integrations, targeting CIOs, CHROs, and industry-specific solutions such as healthcare and technology.
image: https://gocascade.ai/wp-content/uploads/2026/04/Generic-Graphic.png
layout: provider
modified: '2026-10-24'
name: Cascade
nav: Providers
network: true
overview: 'Cascade is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Enterprise, Human Resources, IT, and Automation.


  Cascade''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 18.8
      score: 12.4
      weight: 0.15
    base: 13.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.76
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gocascade-ai/gocascade-ai-2026-11-03T132904.png
security:
- kind: domain-security
  name: Cascade Domain Security
  slug: gocascade-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gocascade-ai
tags:
- Artificial Intelligence
- Enterprise
- Human Resources
- IT
- Automation
- Company
website: https://gocascade.ai/
---
