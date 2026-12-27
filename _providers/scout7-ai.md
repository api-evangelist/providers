---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: API endpoint for Scout7 services (no public documentation found).
  name: Scout7 API
  slug: scout7-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/scout7-ai/plans/scout7-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scout7-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/scout7-ai/llms/scout7-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scout7-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/scout7-ai/hosts/scout7-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scout7-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/scout7-ai/vendors/scout7-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scout7-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scout7-ai/security/scout7-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scout7-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scout7.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://scout7.ai/about
- group: commercial
  title: ''
  type: Pricing
  url: https://scout7.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scout7.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scout7.ai/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://scout7.ai/contact
coverage:
  detail: No public OpenAPI or other machine‑readable contract found on the API host.
  evidence:
  - status: 404
    url: https://api.scout7.ai/openapi.json
  - status: 404
    url: https://api.scout7.ai/openapi.yaml
  - status: 404
    url: https://api.scout7.ai/swagger.json
  - status: 404
    url: https://api.scout7.ai/v1/openapi.json
  - status: 404
    url: https://api.scout7.ai/api-docs
  - status: 404
    url: https://api.scout7.ai/docs
  - status: 404
    url: https://api.scout7.ai/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Scout7 provides organic marketing automation for B2B SaaS companies. Founded by Murali Sid in Brisbane, Australia, the platform automates research, writing, posting, and performance checking of marketing content using AI agents. It offers customizable plans, integrates with popular AI assistants, and aims to eliminate repetitive marketing tasks while keeping human oversight.
image: https://scout7.ai/og?v=4
layout: provider
modified: '2026-11-23'
name: Scout7
nav: Providers
network: true
overview: 'Scout7 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Automation, B2B, Software-as-a-Service, and Artificial Intelligence.


  Scout7''s developer surface includes documentation, pricing, and 9 more developer resources.'
plans:
- name: Scout7 Plans Pricing
  plan_count: 1
  slug: scout7-ai-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 17.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scout7 Domain Security
  slug: scout7-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scout7-ai
tags:
- Marketing
- Automation
- B2B
- Software-as-a-Service
- Artificial Intelligence
website: https://scout7.ai/
---
