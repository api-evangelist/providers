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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/blackswancausallabs-com/hosts/blackswancausallabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blackswancausallabs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/blackswancausallabs-com/vendors/blackswancausallabs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blackswancausallabs-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blackswancausallabs.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blackswancausallabs.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/blackswancausallabs-com/security/blackswancausallabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blackswancausallabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blackswancausallabs.com/
- group: company
  title: ''
  type: Blog
  url: https://blackswancausallabs.com/blog.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/black-swan-causal-labs
- group: docs
  title: ''
  type: Documentation
  url: https://blackswancausallabs.com/methodology.html
- group: operate
  title: ''
  type: Support
  url: https://blackswancausallabs.com/#contact
- group: commercial
  href: https://artifacts.apis.io/blackswancausallabs-com/terms/blackswancausallabs-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blackswancausallabs-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blackswancausallabs-com/privacy/blackswancausallabs-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blackswancausallabs-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blackswancausallabs-com/eligibility/blackswancausallabs-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blackswancausallabs-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blackswancausallabs-com/ai-preferences/blackswancausallabs-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blackswancausallabs-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blackswancausallabs-com/data-license/blackswancausallabs-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blackswancausallabs-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/black-swan-causal-labs/tripod-ai-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/black-swan-causal-labs/tripod-srma-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/black-swan-causal-labs/tripod-llm-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/black-swan-causal-labs/regintel-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/black-swan-causal-labs/target-mcp
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; the site provides only HTML documentation.
  evidence:
  - status: 200
    url: https://blackswancausallabs.com/
  - status: 0
    url: https://api.blackswancausallabs.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Black Swan Causal Labs provides software and methods for real‑world evidence generation, focusing on causal reasoning, study design, evidence assessment, and regulatory intelligence. Their tools integrate domain expertise with AI to help researchers inspect, review, and apply causal inference in healthcare and related fields, aiming to improve decision‑making and policy development.
layout: provider
modified: '2026-10-29'
name: blackswancausallabs-com
nav: Providers
network: true
overview: 'blackswancausallabs-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Causal Inference, and Real-World Evidence.


  blackswancausallabs-com''s developer surface includes engineering blog, documentation, support, and 17 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 15.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.78
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/blackswancausallabs-com/blackswancausallabs-com-2026-11-03T121847.png
security:
- kind: domain-security
  name: blackswancausallabs-com Domain Security
  slug: blackswancausallabs-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: blackswancausallabs-com
tags:
- Company
- Artificial Intelligence
- Healthcare
- Causal Inference
- Real-World Evidence
website: https://blackswancausallabs.com/
---
