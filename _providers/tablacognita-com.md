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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/tablacognita-com/hosts/tablacognita-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tablacognita-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tablacognita-com/vendors/tablacognita-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tablacognita-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tablacognita-com/security/tablacognita-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tablacognita-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tablacognita.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tablacognita.com/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tablacognita.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tablacognita.com/terms
created: '2026-11-26'
description: TablaCognita provides a real‑time markdown editor that integrates AI assistance via its MCP (Markdown Collaboration Platform). Users can write, edit, and restructure documents collaboratively with AI, while the server acts only as a conduit, ensuring that documents never leave the browser. The platform emphasizes privacy, live collaboration, and AI‑driven tooling for enhanced writing workflows.
layout: provider
modified: '2026-11-26'
name: TablaCognita
nav: Providers
network: true
overview: 'TablaCognita is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Collaboration, Markdown, and Editor.


  TablaCognita''s developer surface includes documentation and 6 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 9.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.96
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 9.0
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
  name: TablaCognita Domain Security
  slug: tablacognita-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tablacognita-com
tags:
- Company
- Artificial Intelligence
- Collaboration
- Markdown
- Editor
website: https://www.tablacognita.com/
---
