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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Oshyn Agentic Access
  operation_count: 2
  slug: oshyn-com-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- description: Documentation catalog for Oshyn canonical MCP tools.
  name: Oshyn Tools MCP Catalog
  slug: oshyn-tools-mcp-catalog
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/oshyn-com/agentic-access/oshyn-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oshyn-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/oshyn-com/rules/oshyn-com-rules.yml
  title: ''
  type: Spectral
  url: rules/oshyn-com-rules.yml
- group: design
  href: https://artifacts.apis.io/oshyn-com/conformance/oshyn-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oshyn-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oshyn-com/llms/oshyn-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oshyn-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/oshyn-com/well-known/oshyn-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oshyn-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oshyn-com/hosts/oshyn-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oshyn-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/oshyn-com/security/oshyn-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oshyn-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oshyn.com/
- group: company
  title: ''
  type: Blog
  url: https://www.oshyn.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oshyn.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.oshyn.com/contact
created: '2026-11-20'
description: Oshyn provides Sitecore, AEM, and Optimizely development and integration services to brands and agencies, helping them maximize digital experience platform (DXP) capabilities. The company specializes in CMS integration, digital marketing technology, and custom development to deliver robust, agentic solutions for enterprise clients.
layout: provider
modified: '2026-11-20'
name: Oshyn
nav: Providers
network: true
overview: 'Oshyn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CMS, Digital Marketing, Integration, Development, and DXP.


  The Oshyn catalog on APIs.io includes 1 Spectral governance ruleset.


  Oshyn''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Oshyn API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: oshyn-com-rules
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 15.1
      score: 12.8
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.04
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 80.4
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oshyn Domain Security
  slug: oshyn-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: oshyn-com
tags:
- CMS
- Digital Marketing
- Integration
- Development
- DXP
website: https://www.oshyn.com/
---
