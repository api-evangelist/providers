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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/arlyn-ai/vendors/arlyn-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arlyn-ai-vendors.yml
- group: other
  href: https://artifacts.apis.io/arlyn-ai/a2a/arlyn-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/arlyn-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/arlyn-ai/hosts/arlyn-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arlyn-ai-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.vanta.com/docs/quickstart/manage-vanta
- group: docs
  title: ''
  type: Documentation
  url: https://developer.vanta.com/
- group: auth
  href: https://artifacts.apis.io/arlyn-ai/security/arlyn-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arlyn-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arlynaccess.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/arlynaccess.ai/trust/7d5dquduhnwr145rlfjuz
- group: company
  title: ''
  type: Careers
  url: https://arlynaccess.ai/careers
- group: operate
  title: ''
  type: ContactSales
  url: https://arlynaccess.ai/demo
created: '2026-12-09'
description: 'Arlyn (Arlyn AI, arlynaccess.ai) builds an access intelligence layer for life sciences companies. It turns fragmented U.S. payer policy into structured, machine-readable, cited intelligence: a continuously updated map of plans, employers, TPAs, PBMs, GPOs, formularies, utilization management rules, site-of-care restrictions and benefit designs. Its products cover policy extraction, agentic retrieval and access intelligence, used for rebate and UM validation, coverage tracking, competitor intelligence, access strategy, contract operations and drug launches. Backed by First Round Capital. No public developer API or documentation is advertised on its website.'
image: https://arlynaccess.ai/apple-icon.png
layout: provider
modified: '2026-12-09'
name: Arlyn AI
nav: Providers
network: true
overview: 'Arlyn AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Market Access, Payer Policy, and Healthcare Data.


  Arlyn AI''s developer surface includes getting-started guide, documentation, and 8 more developer resources.'
plans:
- name: Arlyn AI Plans Pricing
  plan_count: 0
  slug: arlyn-ai-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Arlyn AI Rate Limits
  slug: arlyn-ai-rate-limits
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.98
      facet: regulatory
      mean: 12.1
      score: 5.6
      weight: 0.15
    base: 10.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Arlyn AI Domain Security
  slug: arlyn-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arlyn-ai
tags:
- Company
- Life Sciences
- Market Access
- Payer Policy
- Healthcare Data
- Pharmaceuticals
- Artificial Intelligence
website: https://arlynaccess.ai/
---
