---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Brainbase Agentic Access
  operation_count: 4
  slug: brainbase-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.brainbase.com
  baseurl_source: declared
  description: ApiContractController endpoints
  name: Brainbase ApiContract API
  slug: brainbase-apicontract-api
- baseURL: https://api.brainbase.com
  baseurl_source: declared
  description: GeneralController endpoints
  name: Brainbase General API
  slug: brainbase-general-api
artifact_total: 9
collections:
- collection_type: open
  name: API v1 ApiContract API
  slug: open-brainbase-apicontract-api
- collection_type: open
  name: API v1 ApiContract General API
  slug: open-brainbase-general-api
common:
- group: auth
  href: https://artifacts.apis.io/brainbase/security/brainbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brainbase-domain-security.yml
- group: design
  href: https://artifacts.apis.io/brainbase/conventions/brainbase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brainbase-conventions.yml
- group: agent
  href: https://artifacts.apis.io/brainbase/mcp/brainbase-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/brainbase-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brainbase/llms/brainbase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brainbase-llms.txt
- group: other
  href: https://artifacts.apis.io/brainbase/overlays/brainbase-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brainbase-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/brainbase/data-model/brainbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brainbase-data-model.yml
- group: agent
  href: https://artifacts.apis.io/brainbase/well-known/brainbase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brainbase-well-known.yml
- group: agent
  href: https://artifacts.apis.io/brainbase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/brainbase/agentic-access/brainbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brainbase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/brainbase/authentication/brainbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brainbase-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.brainbase.com/
- group: start
  title: ''
  type: Login
  url: https://app.brainbase.com/
created: '2026-07-17'
description: Brainbase is a modern, end-to-end brand-licensing and intellectual-property management platform used by global licensing businesses to run their licensing, partnership and sponsorship programs from a single system of record. The product covers the full IP lifecycle — trademarks, patents, copyrights, licences, products and royalties — consolidating contract management, royalty calculation, sales-data reporting and contract-compliance workflows for brand owners, licensors and their partners. Founded in 2016 in Los Angeles by Nate Cavanaugh, Brainbase raised an $8M Series A in 2020 led by Bessemer Venture Partners and Nosara Capital, and was acquired by PYXiS Software Group (a division of Jonas Software) in 2022. The public marketing apex (www.brainbase.com) no longer resolves post-acquisition; the SaaS application remains live at app.brainbase.com and exposes a small public REST API (bearer/JWT) at api.brainbase.com with an auto-generated OpenAPI document at api.brainbase.com/docs.
  This profile was surfaced from the Bessemer Venture Partners portfolio and enriched by the API Evangelist pipeline from the live API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brainbase.png
layout: provider
modified: '2026-07-18'
name: Brainbase
nav: Providers
network: true
overview: 'Brainbase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: ApiContract API and General API. Tagged areas include Company, Cloud, Intellectual Property, Brand Licensing, and Licensing Management.


  The Brainbase catalog on APIs.io includes 1 Spectral governance ruleset.


  Brainbase''s developer surface includes authentication and 11 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Brainbase API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: brainbase-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.08
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 39.0
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 23.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Brainbase Authentication
  slug: brainbase-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Brainbase Domain Security
  slug: brainbase-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: List Brainbase licensing contracts
  slug: brainbase-list-contracts
  url: https://artifacts.apis.io/brainbase/skills/brainbase-list-contracts.md
slug: brainbase
tags:
- Company
- Cloud
- Intellectual Property
- Brand Licensing
- Licensing Management
- Royalties
- Contracts
- Trademarks
- Software-as-a-Service
website: https://www.brainbase.com/
---
