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
    agent_card: conformant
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for The825 services as described in the documentation.
  name: The825 API
  slug: the825-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/the825-co/plans/the825-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the825-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/the825-co/llms/the825-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the825-co-llms.txt
- group: other
  href: https://artifacts.apis.io/the825-co/a2a/the825-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/the825-co-a2a.yml
- group: agent
  href: https://artifacts.apis.io/the825-co/well-known/the825-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the825-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/the825-co/hosts/the825-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/the825-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/the825-co/vendors/the825-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/the825-co-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.the825.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trust.the825.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trust.the825.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://trust.the825.co/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://the825.co/press/
- group: docs
  title: ''
  type: Documentation
  url: https://trust.the825.co/docs
- group: auth
  href: https://artifacts.apis.io/the825-co/security/the825-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the825-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://the825.co/
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable contract discovery.
  evidence:
  - status: 200
    url: https://trust.the825.co/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: The 825 provides data and workflow tools for educators, counselors, nonprofits, and small teams. It builds systems that help people help others, offering public data, research previews, and practical resources such as the 825 Book. The platform integrates cited public data into decision-making and automates recurring tasks into collaborative workflows, supporting educators and small organizations in their daily operations.
image: https://the825.co/assets/brand/social-share.png
layout: provider
modified: '2026-11-25'
name: The 825
nav: Providers
network: true
overview: 'The 825 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Data, Workflows, Non-Profit, and Small Teams.


  The 825''s developer surface includes pricing, documentation, and 12 more developer resources.'
plans:
- name: The 825 Plans Pricing
  plan_count: 2
  slug: the825-co-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 18.4
      score: 13.1
      weight: 0.15
    base: 19.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The 825 Domain Security
  slug: the825-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the825-co
tags:
- Education
- Data
- Workflows
- Non-Profit
- Small Teams
website: https://the825.co/
---
