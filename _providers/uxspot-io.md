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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: MCP server providing AI assistants access to the UX knowledge base.
  name: UXSpot MCP
  slug: uxspot-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/uxspot-io/llms/uxspot-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uxspot-io-llms.txt
- group: other
  href: https://artifacts.apis.io/uxspot-io/hosts/uxspot-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uxspot-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/uxspot-io/vendors/uxspot-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uxspot-io-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://uxspot.io/changelog
- group: auth
  href: https://artifacts.apis.io/uxspot-io/security/uxspot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uxspot-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uxspot.io/
- group: docs
  title: ''
  type: APIReference
  url: https://uxspot.io/mcp-server
- group: start
  title: ''
  type: GettingStarted
  url: https://uxspot.io/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uxspot.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uxspot.io/terms
coverage:
  checked: '2026-11-27'
  detail: MCP endpoint returns a Cloudflare bot challenge, preventing access to the contract.
  evidence:
  - status: 403
    url: https://uxspot.io/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: UXSpot is a free, independent UX reference and toolkit offering a structured curriculum, interactive checklists, a plain‑English glossary, curated tools, a daily Spot Check game, a Figma plugin, and an MCP server that lets AI assistants query the UX knowledge base. Founded by product designer Soufiane Chraibi in 2021, the site provides open‑source resources and aims to help designers learn fundamentals and work faster.
image: https://uxspot.io/og-image.png
layout: provider
modified: '2026-11-27'
name: UXSpot
nav: Providers
network: true
overview: 'UXSpot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include UX, Design, Tools, Education, and Open Source.


  UXSpot''s developer surface includes changelog, API reference, getting-started guide, and 7 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 18.4
      score: 7.8
      weight: 0.15
    base: 15.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UXSpot Domain Security
  slug: uxspot-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uxspot-io
tags:
- UX
- Design
- Tools
- Education
- Open Source
website: https://uxspot.io/
---
