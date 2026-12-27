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
  href: https://artifacts.apis.io/exstill/hosts/exstill-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exstill-hosts.yml
- group: other
  href: https://artifacts.apis.io/exstill/vendors/exstill-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exstill-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arxiv.org/
- group: auth
  href: https://artifacts.apis.io/exstill/security/exstill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exstill-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exstill.ai/
- group: other
  title: ''
  type: Product
  url: https://exstill.ai/co-processor
- group: other
  title: ''
  type: WhitePaper
  url: https://arxiv.org/abs/2611.18859
created: '2026-12-16'
description: Exstill designs AI silicon and models together, co-designing the chip and the model so that everything the next token needs sits beside the math. Its first result is a co-processor for frontier models, which it describes as the most efficient single-chip processor of the next token, delivering tokens far sooner and with far less energy than today's GPUs without loss in quality, documented in its arXiv paper. Exstill publishes no public developer API or documentation; it was surfaced via the API Evangelist harvest backlog (vc-portfolio, backed by Homebrew).
image: https://exstill.ai/og.png
layout: provider
modified: '2026-12-16'
name: Exstill
nav: Providers
network: true
overview: 'Exstill is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Semiconductors, AI Hardware, and Inference.


  Exstill''s developer surface includes documentation and 6 more developer resources.'
plans:
- name: Exstill Plans Pricing
  plan_count: 0
  slug: exstill-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Exstill Rate Limits
  slug: exstill-rate-limits
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Exstill Domain Security
  slug: exstill-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: exstill
tags:
- Company
- Artificial Intelligence
- Semiconductors
- AI Hardware
- Inference
- Co-Processor
website: https://exstill.ai/
---
