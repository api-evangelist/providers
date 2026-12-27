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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/dill/llms/dill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dill-llms.txt
- group: other
  href: https://artifacts.apis.io/dill/hosts/dill-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dill-hosts.yml
- group: build
  href: https://artifacts.apis.io/dill/integrations/dill-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dill-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/dill/security/dill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dill-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usedill.com/
- group: company
  title: ''
  type: Blog
  url: https://usedill.com/blog
- group: build
  title: ''
  type: Integrations
  url: https://usedill.com/integrations
- group: start
  title: ''
  type: Login
  url: https://app.usedill.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usedill.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usedill.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dilltechnologies
created: '2026-12-15'
description: Dill (Dill Technologies, Inc., usedill.com) is a Y Combinator-backed credit-to-cash platform for construction suppliers, including HVAC, plumbing, electrical and building materials distributors. Dill automates credit applications, online customer payments through a payment portal, AI cash application and collections CRM workflows, and connects to the supplier's existing ERP.
image: https://framerusercontent.com/assets/teYWMotuZauBDHufHFGiExOY.png
layout: provider
modified: '2026-12-15'
name: Dill
nav: Providers
network: true
overview: 'Dill is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounts Receivable, Credit Applications, Payments, and Collection.


  Dill''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Dill Plans Pricing
  plan_count: 0
  slug: dill-plans-pricing
random_paper: 21
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 19.5
      score: 9.3
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dill Domain Security
  slug: dill-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dill
tags:
- Company
- Accounts Receivable
- Credit Applications
- Payments
- Collection
- Cash Application
- Construction
- Fintech
website: https://usedill.com/
---
