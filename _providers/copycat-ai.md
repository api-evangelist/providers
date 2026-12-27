---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/copycat-ai/plans/copycat-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/copycat-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/copycat-ai/llms/copycat-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/copycat-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/copycat-ai/well-known/copycat-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/copycat-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/copycat-ai/hosts/copycat-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/copycat-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/copycat-ai/vendors/copycat-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/copycat-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.runcopycat.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.runcopycat.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.runcopycat.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.runcopycat.com/blog
- group: auth
  href: https://artifacts.apis.io/copycat-ai/security/copycat-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/copycat-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runcopycat.com
coverage:
  checked: '2026-12-15'
  detail: The provider’s API endpoints return HTML SPA shells instead of machine‑readable OpenAPI specifications.
  evidence:
  - status: 200
    url: https://app.runcopycat.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: CopyCat AI provides an AI‑powered workspace for insurance agencies, enabling automated proposal generation, quote comparison, policy checking, and ACORD submissions across commercial and personal lines. The platform streamlines broker workflows with citation‑backed coverage analysis, multi‑office collaboration, and customizable templates, delivering significant time savings for P&C brokers.
image: https://www.runcopycat.com/og/home.jpg
layout: provider
modified: '2026-12-14'
name: CopyCat AI
nav: Providers
network: true
overview: 'CopyCat AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Insurance Agencies, Proposal Builder, and Insurance Software.


  CopyCat AI''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
plans:
- name: CopyCat AI Plans Pricing
  plan_count: 1
  slug: copycat-ai-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 16.6
      score: 10.4
      weight: 0.15
    base: 14.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CopyCat AI Domain Security
  slug: copycat-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: copycat-ai
tags:
- Insurance
- Insurance Agencies
- Proposal Builder
- Insurance Software
website: https://runcopycat.com
---
