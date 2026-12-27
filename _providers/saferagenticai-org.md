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
  href: https://artifacts.apis.io/saferagenticai-org/llms/saferagenticai-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saferagenticai-org-llms.txt
- group: other
  href: https://artifacts.apis.io/saferagenticai-org/hosts/saferagenticai-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saferagenticai-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/saferagenticai-org/vendors/saferagenticai-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saferagenticai-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/saferagenticai-org/security/saferagenticai-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saferagenticai-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.saferagenticai.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.saferagenticai.org/framework.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.saferagenticai.org/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.saferagenticai.org/terms.html
coverage:
  checked: '2026-11-23'
  detail: The Safer Agentic AI site provides guidance and documentation but offers no public API or machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.saferagenticai.org/
  reason: not-a-software-company
  state: none
created: '2026-11-23'
description: Safer Agentic AI is a community-driven initiative providing a contemporary guide to AI safety, focusing on agentic systems. It offers a comprehensive framework, glossary, principles, and self‑check tools for developers, policymakers, and safety engineers. The site includes resources such as a book, sample chapters, and detailed guidance on alignment, value embedding, security, and governance of autonomous AI.
image: https://www.saferagenticai.org/assets/figures/og-image.png
layout: provider
modified: '2026-11-23'
name: Safer Agentic AI
nav: Providers
network: true
overview: 'Safer Agentic AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Safety, Community, Governance, Ethics, and Documentation.


  Safer Agentic AI''s developer surface includes documentation and 7 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.65
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Safer Agentic AI Domain Security
  slug: saferagenticai-org-domain-security
  summary_line: TLSv1.3
slug: saferagenticai-org
tags:
- AI Safety
- Community
- Governance
- Ethics
- Documentation
website: https://www.saferagenticai.org/
---
