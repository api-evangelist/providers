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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Grabblist MCP (Machine Control Protocol) documentation
  name: Grabblist MCP
  slug: grabblist-mcp
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/grabbitapp-com/conformance/grabbitapp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grabbitapp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/grabbitapp-com/llms/grabbitapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grabbitapp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/grabbitapp-com/well-known/grabbitapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grabbitapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/grabbitapp-com/hosts/grabbitapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grabbitapp-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grabbitapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grabbitapp.com/privacy
- group: start
  title: ''
  type: Login
  url: https://grabbitapp.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://grabbitapp.com/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://grabbitapp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://grabbitapp.com/blog/mcp-setup-guide
- group: auth
  href: https://artifacts.apis.io/grabbitapp-com/security/grabbitapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grabbitapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grabbitapp.com/
created: '2026-11-10'
description: Grabblist is a free Chrome extension that lets users save products, videos, and articles from any website into a personal notebook. It provides side‑by‑side price comparison across stores, organization into collections and budgets, and AI integration with ChatGPT or Claude for automated research. The service is aimed at shoppers and power users who browse and decide on items online.
image: https://grabbitapp.com/og-image.png
layout: provider
modified: '2026-11-10'
name: Grabblist
nav: Providers
network: true
overview: 'Grabblist is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Browser Extension, Shopping Assistant, AI Integration, and Personal Notebook.


  Grabblist''s developer surface includes documentation, engineering blog, getting-started guide, and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 17.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 19.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grabbitapp-com/grabbitapp-com-2026-12-08T213042.png
security:
- kind: domain-security
  name: Grabblist Domain Security
  slug: grabbitapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: grabbitapp-com
tags:
- Browser Extension
- Shopping Assistant
- AI Integration
- Personal Notebook
website: https://grabbitapp.com/
---
