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
    agent_skills: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Global Election Index Agentic Access
  operation_count: 15
  slug: electionindex-org-agentic-access
  summary_line: 15 operations · 1 acting
api_count: 1
apis:
- baseURL: https://electionindex.org
  baseurl_source: declared
  description: The Authorities API from Global Election Index — 1 operation(s) for authorities.
  name: Global Election Index Authorities API
  slug: electionindex-org-authorities-api
- baseURL: https://electionindex.org
  baseurl_source: declared
  description: The Check API from Global Election Index — 1 operation(s) for check.
  name: Global Election Index Check API
  slug: electionindex-org-check-api
- baseURL: https://electionindex.org
  baseurl_source: declared
  description: The Corrections API from Global Election Index — 1 operation(s) for corrections.
  name: Global Election Index Corrections API
  slug: electionindex-org-corrections-api
- baseURL: https://electionindex.org
  baseurl_source: declared
  description: The Countries API from Global Election Index — 1 operation(s) for countries.
  name: Global Election Index Countries API
  slug: electionindex-org-countries-api
- baseURL: https://electionindex.org
  baseurl_source: declared
  description: The Discovered API from Global Election Index — 1 operation(s) for discovered.
  name: Global Election Index Discovered API
  slug: electionindex-org-discovered-api
- baseURL: https://electionindex.org
  baseurl_source: declared
  description: The Elections API from Global Election Index — 5 operation(s) for elections.
  name: Global Election Index Elections API
  slug: electionindex-org-elections-api
- baseURL: https://electionindex.org
  baseurl_source: declared
  description: The Health API from Global Election Index — 1 operation(s) for health.
  name: Global Election Index Health API
  slug: electionindex-org-health-api
- baseURL: https://electionindex.org
  baseurl_source: declared
  description: The Poll Blackouts API from Global Election Index — 1 operation(s) for poll blackouts.
  name: Global Election Index Poll Blackouts API
  slug: electionindex-org-poll-blackouts-api
- baseURL: https://electionindex.org
  baseurl_source: declared
  description: The Pollsters API from Global Election Index — 2 operation(s) for pollsters.
  name: Global Election Index Pollsters API
  slug: electionindex-org-pollsters-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/electionindex-org/capabilities/electionindex-org-capability-edges.yml
  title: Global Election Index Business Capability Map
  type: CapabilityMap
  url: capabilities/electionindex-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/electionindex-org/agentic-access/electionindex-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/electionindex-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/electionindex-org/rules/electionindex-org-rules.yml
  title: ''
  type: Spectral
  url: rules/electionindex-org-rules.yml
- group: agent
  href: https://artifacts.apis.io/electionindex-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/electionindex-org/errors/electionindex-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/electionindex-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/electionindex-org/conformance/electionindex-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/electionindex-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/electionindex-org/llms/electionindex-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/electionindex-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/electionindex-org/well-known/electionindex-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/electionindex-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/electionindex-org/hosts/electionindex-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/electionindex-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/electionindex-org/vendors/electionindex-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/electionindex-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://electionindex.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://electionindex.org/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://electionindex.org/docs
- group: auth
  href: https://artifacts.apis.io/electionindex-org/security/electionindex-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electionindex-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://electionindex.org/
created: '2026-11-06'
description: Global Election Index provides a comprehensive catalog of national elections worldwide, detailing polling dates, result timelines, vote counting authorities, and official result sources. The platform offers data in CSV, API, and MCP formats under a CC BY 4.0 license, encouraging open access and community contributions. It aims to improve transparency and accessibility of election information for researchers, journalists, and the public.
image: https://electionindex.org/og.jpg
layout: provider
modified: '2026-11-06'
name: Global Election Index
nav: Providers
network: true
overview: 'Global Election Index publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authorities API, Check API, Corrections API, and 6 more. Tagged areas include Data, Elections, Transparency, and Open Data.


  The Global Election Index catalog on APIs.io includes 1 Spectral governance ruleset.


  Global Election Index''s developer surface includes API reference and 14 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Global Election Index API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: electionindex-org-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 13.3
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.87
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 47.4
    developer_ergonomics: 8.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Global Election Index Domain Security
  slug: electionindex-org-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: electionindex-org-fetch-election-data
  slug: electionindex-org-fetch-election-data
  url: https://artifacts.apis.io/electionindex-org/skills/electionindex-org-fetch-election-data.md
slug: electionindex-org
tags:
- Data
- Elections
- Transparency
- Open Data
website: https://electionindex.org/
---
