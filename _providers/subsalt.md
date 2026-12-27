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
api_count: 1
apis:
- description: Subsalt provides a privacy‑preserving platform for health data, enabling synthetic digital twins and a secure runtime for PHI analysis.
  name: Subsalt API
  slug: subsalt-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/subsalt/conformance/subsalt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/subsalt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/subsalt/llms/subsalt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/subsalt-llms.txt
- group: other
  href: https://artifacts.apis.io/subsalt/hosts/subsalt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/subsalt-hosts.yml
- group: other
  href: https://artifacts.apis.io/subsalt/vendors/subsalt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/subsalt-vendors.yml
- group: build
  href: https://artifacts.apis.io/subsalt/packages/subsalt-packages.yml
  title: ''
  type: SDKs
  url: packages/subsalt-packages.yml
- group: build
  href: https://artifacts.apis.io/subsalt/packages/subsalt-packages.yml
  title: ''
  type: Packages
  url: packages/subsalt-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://subsalt.ai/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://subsalt.ai/security/vulnerabilities
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://subsalt.ai/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://subsalt.ai/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://subsalt.ai/news/releases/secure-runtime-datavant-expert-determination
- group: auth
  href: https://artifacts.apis.io/subsalt/security/subsalt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/subsalt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://subsalt.ai/
created: '2026-12-18'
description: Subsalt provides a privacy‑preserving platform for health data, enabling synthetic digital twins for exploration and a secure runtime for PHI analysis. Their solution lets AI models access patient data safely, offering compliance with HIPAA and SOC2 Type 2, and integrates with ChatGPT via a plugin. Subsalt aims to accelerate data‑driven healthcare research while protecting privacy by default.
image: https://subsalt.ai/assets/social-card.png
layout: provider
modified: '2026-12-18'
name: Subsalt
nav: Providers
network: true
overview: 'Subsalt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health Data, Synthetic Data, Secure Runtime, Healthcare AI, and Data Governance.


  Subsalt''s developer surface includes changelog and 12 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    base: 16.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Subsalt Domain Security
  slug: subsalt-domain-security
  summary_line: TLSv1.3 · HSTS
slug: subsalt
tags:
- Health Data
- Synthetic Data
- Secure Runtime
- Healthcare AI
- Data Governance
- Compliance
website: https://subsalt.ai/
---
