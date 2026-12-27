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
    consent_identity: signal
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/paperagent-dev/plans/paperagent-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paperagent-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/paperagent-dev/llms/paperagent-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paperagent-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/paperagent-dev/well-known/paperagent-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paperagent-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/paperagent-dev/hosts/paperagent-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paperagent-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/paperagent-dev/vendors/paperagent-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paperagent-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/paperagent-dev/security/paperagent-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paperagent-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paperagent.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://paperagent.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://paperagent.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paperagent.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paperagent.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://paperagent.dev/support
created: '2026-11-20'
description: PaperAgent provides a service that lets AI agents like ChatGPT, Claude, and Muse.ai send real USPS letters on behalf of users. By integrating with the PaperAgent MCP, developers can generate, preview, and mail letters directly from AI prompts, with pricing transparent at $4.99 per standard letter. The platform handles printing, stamping, and mailing within one business day, offering tracking for certified mail and ensuring privacy by deleting content after mailing.
image: https://paperagent.dev/og-image.png
layout: provider
modified: '2026-11-20'
name: PaperAgent
nav: Providers
network: true
overview: 'PaperAgent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Mail, USPS, and Automation.


  PaperAgent''s developer surface includes documentation, pricing, support, and 9 more developer resources.'
plans:
- name: PaperAgent Plans Pricing
  plan_count: 2
  slug: paperagent-dev-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PaperAgent Domain Security
  slug: paperagent-dev-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: paperagent-dev
tags:
- Company
- Artificial Intelligence
- Mail
- USPS
- Automation
- Services
website: https://paperagent.dev/
---
