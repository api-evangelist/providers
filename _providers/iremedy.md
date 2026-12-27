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
    agent_skills: documented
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
  score: 0.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/iremedy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/iremedy/llms/iremedy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iremedy-llms.txt
- group: other
  href: https://artifacts.apis.io/iremedy/hosts/iremedy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iremedy-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.iremedy.com/portal/en/home
- group: auth
  href: https://artifacts.apis.io/iremedy/security/iremedy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iremedy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iremedy.com
- group: docs
  title: ''
  type: Documentation
  url: https://iremedy.com/platform
- group: docs
  title: ''
  type: APIReference
  url: https://iremedy.com/platform
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iremedy.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iremedy.com/terms-of-use
created: '2026-12-04'
description: iRemedy Healthcare Companies, Inc. provides a comprehensive AI‑powered platform that connects manufacturers, pharmacies, and healthcare providers across the United States. Founded in 2013, the company offers a unified API layer for product catalog access, pricing, regulatory compliance, and cold‑chain logistics, leveraging patented technology and partnerships with major distributors. iRemedy’s services enable transparent sourcing of APIs, peptides, and medical supplies, supporting both 503A and 503B compounding operations with end‑to‑end traceability and real‑time inventory intelligence.
image: https://iremedy.com/assets/images/og-default.png
layout: provider
modified: '2026-12-04'
name: iRemedy Healthcare
nav: Providers
network: true
overview: 'iRemedy Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Supply Chain, Pharmaceuticals, Artificial Intelligence, and Company.


  iRemedy Healthcare''s developer surface includes support, documentation, API reference, and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 10.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.5
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.4
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: unknown
    skills: derived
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
screenshot: https://apis.io/screenshots/iremedy/iremedy-2026-12-08T221251.png
security:
- kind: domain-security
  name: iRemedy Healthcare Domain Security
  slug: iremedy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: getting-started
  slug: iremedy-getting_started
  url: https://artifacts.apis.io/iremedy/skills/iremedy-getting_started.md
slug: iremedy
tags:
- Healthcare
- Supply Chain
- Pharmaceuticals
- Artificial Intelligence
- Company
website: https://iremedy.com
---
