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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Run Nano Banana prompt recipes via the MCP server.
  name: Banana Prompt MCP Server
  slug: banana-prompt-mcp-server
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/banana-prompt-org/plans/banana-prompt-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/banana-prompt-org-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/banana-prompt-org/llms/banana-prompt-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/banana-prompt-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/banana-prompt-org/well-known/banana-prompt-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/banana-prompt-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/banana-prompt-org/hosts/banana-prompt-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/banana-prompt-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/banana-prompt-org/vendors/banana-prompt-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/banana-prompt-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/banana-prompt-org/security/banana-prompt-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banana-prompt-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://banana-prompt.org
- group: docs
  title: ''
  type: Documentation
  url: https://banana-prompt.org/mcp-server
- group: company
  title: ''
  type: Blog
  url: https://banana-prompt.org/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://banana-prompt.org/pricing
- group: start
  title: ''
  type: SignUp
  url: https://banana-prompt.org/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://banana-prompt.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://banana-prompt.org/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://banana-prompt.org/support
coverage:
  checked: '2026-12-13'
  detail: MCP server page is a JavaScript SPA with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://banana-prompt.org/mcp-server
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Nano Banana Prompts offers a web tool for generating AI‑crafted image prompts. The site provides a catalog of tested recipes that users can copy or run directly, covering figurine, photo‑edit, interior and other creative prompts. Each recipe includes editable parts highlighted in yellow, enabling quick customization. The platform also hosts a pricing page, blog, FAQ, and an MCP server for integration, with clear terms of service and privacy policies.
image: https://banana-prompt.org/og.jpg
layout: provider
modified: '2026-12-13'
name: Nano Banana Prompts
nav: Providers
network: true
overview: 'Nano Banana Prompts is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Prompts, AI Art, and Credit.


  Nano Banana Prompts'' developer surface includes documentation, engineering blog, pricing, signup flow, support, and 9 more developer resources.'
plans:
- name: Nano Banana Prompts Plans Pricing
  plan_count: 9
  slug: banana-prompt-org-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nano Banana Prompts Domain Security
  slug: banana-prompt-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: banana-prompt-org
tags:
- Prompts
- AI Art
- Credit
website: https://banana-prompt.org
---
