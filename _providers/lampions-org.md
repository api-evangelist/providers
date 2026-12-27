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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 7.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Lampions Agentic Access
  operation_count: 1
  slug: lampions-org-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Official public election results API providing JSON data for French Assembly, Senate and European Parliament votes. No authentication required.
  name: Lampions API
  slug: lampions-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/lampions-org/agentic-access/lampions-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lampions-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lampions-org/rules/lampions-org-rules.yml
  title: ''
  type: Spectral
  url: rules/lampions-org-rules.yml
- group: design
  href: https://artifacts.apis.io/lampions-org/errors/lampions-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lampions-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lampions-org/conformance/lampions-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lampions-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lampions-org/llms/lampions-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lampions-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/lampions-org/well-known/lampions-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lampions-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/lampions-org/hosts/lampions-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lampions-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/lampions-org/vendors/lampions-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lampions-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lampions.org/mentions-legales
- group: auth
  href: https://artifacts.apis.io/lampions-org/security/lampions-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lampions-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lampions.org/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lampions.org/.well-known/agent-skills/index.json
created: '2026-11-14'
description: Lampions is a citizen-driven platform that gamifies French democratic processes. It aggregates official open data from sources like INSEE, geo.api.gouv.fr, and the French government to let users simulate votes in the Assembly, Senate, and European Parliament. The site is non‑commercial, hosted on Vercel, and emphasizes transparency and independent civic engagement.
image: https://lampions.org/og.png
layout: provider
modified: '2026-11-14'
name: Lampions
nav: Providers
network: true
overview: 'Lampions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Lampions catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Lampions API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: lampions-org-rules
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 12.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.97
  coverage:
    artifact_dirs: 14
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 75.0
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
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lampions-org/lampions-org-2026-12-08T223857.png
security:
- kind: domain-security
  name: Lampions Domain Security
  slug: lampions-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lampions-org
tags:
- Company
website: https://lampions.org/
---
